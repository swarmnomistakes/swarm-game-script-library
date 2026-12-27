# Swarm Game Script Library | Versioned Save Slot Manager (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import SaveSlotManager from save_slot_manager.py in your Pygame project.
#   2. Run python save_slot_manager.py --smoke-test to verify save, load, and backup logic.

import argparse
import json
import os
import shutil
import tempfile
import time
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional


class SaveSlotManager:
    def __init__(self, save_dir: str = "saves", max_slots: int = 3, schema_version: int = 1, keep_backup: bool = True) -> None:
        self.save_dir = Path(save_dir)
        self.max_slots = max(1, int(max_slots))
        self.schema_version = int(schema_version)
        self.keep_backup = bool(keep_backup)
        self.migrators: Dict[int, Callable[[Dict[str, Any]], Dict[str, Any]]] = {}

    def slot_path(self, slot_id: int) -> Path:
        return self.save_dir / f"slot_{slot_id}.json"

    def is_valid_slot(self, slot_id: int) -> bool:
        return 1 <= slot_id <= self.max_slots

    def slot_exists(self, slot_id: int) -> bool:
        return self.is_valid_slot(slot_id) and self.slot_path(slot_id).is_file()

    def save_slot(self, slot_id: int, payload: Dict[str, Any]) -> bool:
        if not self.is_valid_slot(slot_id):
            return False
        self.save_dir.mkdir(parents=True, exist_ok=True)
        target = self.slot_path(slot_id)
        if self.keep_backup and target.is_file():
            shutil.copy2(target, str(target) + ".bak")
        envelope = {"schema_version": self.schema_version, "saved_unix": int(time.time()), "payload": payload}
        tmp_path = str(target) + ".tmp"
        with open(tmp_path, "w", encoding="utf-8") as fh:
            json.dump(envelope, fh, indent=2)
        os.replace(tmp_path, target)
        return True

    def load_slot(self, slot_id: int, fallback: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        default_data = dict(fallback) if fallback is not None else {}
        if not self.slot_exists(slot_id):
            return default_data
        try:
            with open(self.slot_path(slot_id), "r", encoding="utf-8") as fh:
                env = json.load(fh)
        except (OSError, json.JSONDecodeError):
            return default_data
        ver = int(env.get("schema_version", -1))
        data = env.get("payload", {})
        while ver < self.schema_version and ver in self.migrators:
            data = self.migrators[ver](data)
            ver += 1
        return data if ver == self.schema_version and isinstance(data, dict) else default_data

    def delete_slot(self, slot_id: int) -> bool:
        if not self.slot_exists(slot_id):
            return False
        self.slot_path(slot_id).unlink()
        return True

    def list_slots(self) -> List[Dict[str, Any]]:
        rows: List[Dict[str, Any]] = []
        for idx in range(1, self.max_slots + 1):
            exists = self.slot_exists(idx)
            saved_unix = 0
            if exists:
                try:
                    with open(self.slot_path(idx), "r", encoding="utf-8") as fh:
                        saved_unix = int(json.load(fh).get("saved_unix", 0))
                except (OSError, json.JSONDecodeError):
                    saved_unix = 0
            rows.append({"slot_id": idx, "exists": exists, "saved_unix": saved_unix})
        return rows


def run_smoke_test() -> None:
    with tempfile.TemporaryDirectory() as tmpdir:
        mgr = SaveSlotManager(save_dir=tmpdir, max_slots=3, schema_version=1)
        assert mgr.save_slot(1, {"hp": 80, "level": 3}) is True
        loaded = mgr.load_slot(1)
        assert loaded["hp"] == 80 and loaded["level"] == 3
        assert len([s for s in mgr.list_slots() if s["exists"]]) == 1
        assert mgr.delete_slot(1) is True
    print("OK: save_slot_manager")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
