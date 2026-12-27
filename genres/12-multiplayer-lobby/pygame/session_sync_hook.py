# Swarm Game Script Library | Multiplayer Session Sync Hook (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import SessionSyncHook alongside lobby_state_manager.py.
#   2. Headless check: python session_sync_hook.py --smoke-test.

import argparse
import json
from typing import Any, Dict, Optional


class SessionSyncHook:
    def __init__(self) -> None:
        self.last_sequence = 0

    def encode_snapshot(self, snapshot: Dict[str, Any]) -> str:
        self.last_sequence += 1
        return json.dumps({"seq": self.last_sequence, "type": "lobby_snapshot", "data": snapshot})

    def decode_packet(self, raw_json: str) -> Optional[Dict[str, Any]]:
        try:
            pkt = json.loads(raw_json)
        except json.JSONDecodeError:
            return None
        if not isinstance(pkt, dict) or int(pkt.get("seq", 0)) <= self.last_sequence:
            return None
        self.last_sequence = int(pkt["seq"])
        data = pkt.get("data")
        return data if isinstance(data, dict) else None


def run_smoke_test() -> None:
    tx, rx = SessionSyncHook(), SessionSyncHook()
    pkt = tx.encode_snapshot({"room_code": "SWARM1", "players": []})
    decoded = rx.decode_packet(pkt)
    assert decoded is not None and decoded["room_code"] == "SWARM1" and rx.decode_packet(pkt) is None
    print("OK: session_sync_hook")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
