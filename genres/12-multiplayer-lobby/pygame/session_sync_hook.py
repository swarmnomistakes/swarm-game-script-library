# Swarm Game Script Library | Multiplayer Session Sync Hook (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import SessionSyncHook alongside lobby_state_manager.py.
#   2. Headless check: python session_sync_hook.py --smoke-test.

import argparse
import json
import math
import uuid
from typing import Any, Dict, Optional


class SessionSyncHook:
    def __init__(self, sender_id: Optional[str] = None) -> None:
        self.sender_id = str(sender_id or uuid.uuid4().hex)
        self.outbound_sequence = 0
        self.inbound_sequences: Dict[str, int] = {}
        self.last_sequence = 0

    def encode_snapshot(self, snapshot: Dict[str, Any], sender_id: Optional[str] = None) -> str:
        self.outbound_sequence += 1
        self.last_sequence = self.outbound_sequence
        sid = str(sender_id if sender_id is not None else self.sender_id)
        return json.dumps({
            "seq": self.outbound_sequence,
            "sender": sid,
            "type": "lobby_snapshot",
            "data": snapshot,
        })

    def decode_packet(self, raw_json: str, sender_id: Optional[str] = None) -> Optional[Dict[str, Any]]:
        if not isinstance(raw_json, str):
            return None
        try:
            pkt = json.loads(raw_json)
        except (json.JSONDecodeError, TypeError):
            return None
        if not isinstance(pkt, dict):
            return None
        raw_seq = pkt.get("seq")
        if isinstance(raw_seq, bool) or raw_seq is None:
            return None
        try:
            if isinstance(raw_seq, float) and not math.isfinite(raw_seq):
                return None
            seq = int(raw_seq)
        except (ValueError, TypeError, OverflowError):
            return None
        if seq <= 0:
            return None
        sid = str(sender_id if sender_id is not None else pkt.get("sender", "default"))
        prev_in = self.inbound_sequences.get(sid, 0)
        if seq <= prev_in:
            return None
        data = pkt.get("data")
        if not isinstance(data, dict):
            return None
        self.inbound_sequences[sid] = seq
        return data


def run_smoke_test() -> None:
    peer_a, peer_b = SessionSyncHook("peer_a"), SessionSyncHook("peer_b")
    pkt_a = peer_a.encode_snapshot({"room_code": "SWARM1", "from": "A"})
    pkt_b = peer_b.encode_snapshot({"room_code": "SWARM1", "from": "B"})
    decoded_b = peer_a.decode_packet(pkt_b)
    assert decoded_b is not None and decoded_b["from"] == "B"
    assert peer_a.decode_packet(pkt_b) is None
    assert peer_b.decode_packet(pkt_a) is not None
    assert peer_a.decode_packet('{"seq": "bad", "data": {}}') is None
    print("OK: session_sync_hook")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
