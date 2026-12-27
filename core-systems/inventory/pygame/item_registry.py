# Swarm Game Script Library | Inventory Item Registry (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import ItemDef and ItemRegistry from item_registry.py.
#   2. Register items before passing the registry into InventoryManager.

from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass(frozen=True)
class ItemDef:
    item_id: str
    name: str
    max_stack: int = 99
    weight: float = 0.5
    value: int = 10
    category: str = "misc"


class ItemRegistry:
    def __init__(self) -> None:
        self._items: Dict[str, ItemDef] = {}

    def register(self, item: ItemDef) -> None:
        self._items[item.item_id] = item

    def get(self, item_id: str) -> Optional[ItemDef]:
        return self._items.get(item_id)

    def list_items(self) -> List[ItemDef]:
        return list(self._items.values())
