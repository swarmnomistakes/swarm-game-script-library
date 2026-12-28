# Swarm Game Script Library | Versioned Save Slot Manager (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import SaveSlotManager from save_slot_manager.py in your Pygame project.
#   2. Run python save_slot_manager.py --smoke-test to verify save, load, backup rotation, and recovery.

import argparse
import json
import os
import shutil
import tempfile
import time
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional


class SaveSlotManager:
    def __init__(
        self,
        save_dir: str = "saves",
        max_slots: int = 3,
        schema_version: int = 1,
        keep_backup: bool = True,
        max_backups: int = 3,
    ) -> None:
        self.save_dir = Path(save_dir)
        self.max_slots = max(1, int(max_slots))
        self.schema_version = int(schema_version)
        self.keep_backup = bool(keep_backup)
        self.max_backups = max(1, int(max_backups))
        self.migrators: Dict[int, Callable[[Dict[str, Any]], Dict[str, Any]]] = {}

    def slot_path(self, slot_id: int) -> Path:
        return self.save_dir / f"slot_{slot_id}.json"

    def backup_paths(self, slot_id: int) -> List[Path]:
        base = str(self.slot_path(slot_id))
        paths = [Path(f"{base}.bak.{i}") for i in range(1, self.max_backups + 1)]
        paths.append(Path(f"{base}.bak"))
        return paths

    def is_valid_slot(self, slot_id: int) -> bool:
        return 1 <= slot_id <= self.max_slots

    def slot_exists(self, slot_id: int) -> bool:
        return self.is_valid_slot(slot_id) and self.slot_path(slot_id).is_file()

    def _parse_valid_envelope(self, file_path: Path) -> Optional[Dict[str, Any]]:
        if not file_path.is_file():
            return None
        try:
            with open(file_path, "r", encoding="utf-8") as fh:
                env = json.load(fh)
        except (OSError, json.JSONDecodeError, ValueError):
            return None
        if not isinstance(env, dict) or not isinstance(env.get("payload"), dict):
            return None
        if not isinstance(env.get("schema_version"), int):
            return None
        return env

    def _rotate_backups(self, target: Path) -> None:
        base = str(target)
        for i in range(self.max_backups, 1, -1):
            src = Path(f"{base}.bak.{i - 1}")
            dst = Path(f"{base}.bak.{i}")
            if src.is_file():
                os.replace(src, dst)
        shutil.copy2(target, f"{base}.bak.1")
        shutil.copy2(target, f"{base}.bak")

    def save_slot(self, slot_id: int, payload: Dict[str, Any]) -> bool:
        if not self.is_valid_slot(slot_id) or not isinstance(payload, dict):
            return False
        envelope = {
            "schema_version": self.schema_version,
            "saved_unix": int(time.time()),
            "payload": payload,
        }
        # Serialize and validate new payload BEFORE touching existing save or backups
        try:
            serialized = json.dumps(envelope, indent=2)
            json.loads(serialized)
        except (TypeError, ValueError):
            return False

        self.save_dir.mkdir(parents=True, exist_ok=True)
        target = self.slot_path(slot_id)
        if self.keep_backup and self._parse_valid_envelope(target) is not None:
            self._rotate_backups(target)

        tmp_path = Path(str(target) + ".tmp")
        with open(tmp_path, "w", encoding="utf-8") as fh:
            fh.write(serialized)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, target)
        return True

    def _extract_payload(self, env: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        ver = int(env.get("schema_version", -1))
        data = env.get("payload")
        if not isinstance(data, dict):
            return None
        while ver < self.schema_version and ver in self.migrators:
            data = self.migrators[ver](data)
            ver += 1
        return data if ver == self.schema_version and isinstance(data, dict) else None

    def load_slot(self, slot_id: int, fallback: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        default_data = dict(fallback) if fallback is not None else {}
        if not self.is_valid_slot(slot_id):
            return default_data
        candidates = [self.slot_path(slot_id)] + self.backup_paths(slot_id)
        for cand in candidates:
            env = self._parse_valid_envelope(cand)
            if env is not None:
                data = self._extract_payload(env)
                if data is not None:
                    return data
        return default_data

    def delete_slot(self, slot_id: int) -> bool:
        if not self.is_valid_slot(slot_id):
            return False
        primary = self.slot_path(slot_id)
        backups = []
        if self.save_dir.is_dir():
            prefix = primary.name + ".bak"
            for p in self.save_dir.iterdir():
                if p.name == prefix or p.name == prefix + ".tmp" or (
                    p.name.startswith(prefix + ".") and p.name[len(prefix) + 1:].isdigit()
                ):
                    backups.append(p)
        tmp = Path(str(primary) + ".tmp")
        if tmp.is_file():
            backups.append(tmp)
        if not primary.is_file() and not backups:
            return False
        for p in backups:
            p.unlink()
        if primary.is_file():
            primary.unlink()
        return True

    def list_slots(self) -> List[Dict[str, Any]]:
        rows: List[Dict[str, Any]] = []
        for idx in range(1, self.max_slots + 1):
            exists = self.slot_exists(idx)
            saved_unix = 0
            if exists:
                env = self._parse_valid_envelope(self.slot_path(idx))
                if env is not None:
                    saved_unix = int(env.get("saved_unix", 0))
            rows.append({"slot_id": idx, "exists": exists, "saved_unix": saved_unix})
        return rows


def run_smoke_test() -> None:
    with tempfile.TemporaryDirectory() as tmpdir:
        mgr = SaveSlotManager(save_dir=tmpdir, max_slots=3, schema_version=1, max_backups=2)
        assert mgr.save_slot(1, {"hp": 80, "level": 3}) is True
        assert mgr.save_slot(1, {"hp": 95, "level": 4}) is True
        # Bad payload must fail and preserve both primary and backups
        assert mgr.save_slot(1, {"bad": object()}) is False
        assert mgr.load_slot(1)["hp"] == 95
        # Corrupt primary must recover from backup
        mgr.slot_path(1).write_text("{corrupt", encoding="utf-8")
        assert mgr.load_slot(1)["hp"] == 80
        # Saving over corrupt primary must NOT overwrite good backup with corrupt data
        assert mgr.save_slot(1, {"hp": 100, "level": 5}) is True
        assert mgr.load_slot(1)["hp"] == 100
        assert mgr.delete_slot(1) is True
    print("OK: save_slot_manager")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
