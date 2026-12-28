# Swarm Game Script Library | Stackable Inventory Manager (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import InventoryManager from inventory_manager.py.
#   2. Run python inventory_manager.py --smoke-test to verify stacking, removal, and JSON serialization.

import argparse
import json
from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass
class InventorySlot:
    item_id: str = ""
    qty: int = 0
    max_stack: int = 99

    @property
    def is_empty(self) -> bool:
        return not self.item_id or self.qty <= 0


class InventoryManager:
    def __init__(self, slot_count: int = 20) -> None:
        self.slots: List[InventorySlot] = [InventorySlot() for _ in range(max(1, slot_count))]

    def add_item(self, item_id: str, amount: int, max_stack: int = 99) -> int:
        if not item_id or amount <= 0:
            return amount
        cap = max(1, int(max_stack))
        rem = int(amount)
        for slot in self.slots:
            if slot.item_id == item_id and slot.qty < cap:
                take = min(cap - slot.qty, rem)
                slot.qty += take
                rem -= take
                if rem == 0:
                    return 0
        for slot in self.slots:
            if slot.is_empty:
                take = min(cap, rem)
                slot.item_id = item_id
                slot.qty = take
                slot.max_stack = cap
                rem -= take
                if rem == 0:
                    return 0
        return rem

    def remove_item(self, item_id: str, amount: int) -> int:
        if not item_id or amount <= 0:
            return 0
        rem = int(amount)
        for slot in reversed(self.slots):
            if slot.item_id == item_id:
                take = min(slot.qty, rem)
                slot.qty -= take
                rem -= take
                if slot.qty <= 0:
                    slot.item_id = ""
                    slot.qty = 0
                if rem == 0:
                    break
        return int(amount) - rem

    def count_item(self, item_id: str) -> int:
        return sum(s.qty for s in self.slots if s.item_id == item_id)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "slot_count": len(self.slots),
            "slots": [
                {"item_id": s.item_id, "qty": s.qty, "max_stack": s.max_stack}
                for s in self.slots
            ],
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict())

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "InventoryManager":
        raw_slots = data.get("slots", []) if isinstance(data, dict) else []
        slot_count = max(1, int(data.get("slot_count", len(raw_slots) or 1)))
        mgr = cls(slot_count=slot_count)
        for idx, entry in enumerate(raw_slots[:slot_count]):
            if isinstance(entry, dict):
                item_id = str(entry.get("item_id", ""))
                qty = max(0, int(entry.get("qty", 0)))
                max_stack = max(1, int(entry.get("max_stack", 99)))
                if item_id and qty > 0:
                    mgr.slots[idx] = InventorySlot(item_id=item_id, qty=min(qty, max_stack), max_stack=max_stack)
        return mgr

    @classmethod
    def from_json(cls, raw_json: str) -> "InventoryManager":
        return cls.from_dict(json.loads(raw_json))


def run_smoke_test() -> None:
    inv = InventoryManager(slot_count=2)
    assert inv.add_item("wood", 15, max_stack=10) == 0
    assert inv.add_item("wood", 10, max_stack=10) == 5
    assert inv.remove_item("wood", 12) == 12
    assert inv.count_item("wood") == 8
    restored = InventoryManager.from_json(inv.to_json())
    assert restored.count_item("wood") == 8 and len(restored.slots) == 2
    print("OK: inventory_manager")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
