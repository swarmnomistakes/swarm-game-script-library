# Swarm Game Script Library | Recipe Crafting System (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import CraftingSystem alongside survival_vitals.py.
#   2. Headless check: python crafting_system.py --smoke-test.

import argparse
from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class Recipe:
    recipe_id: str
    ingredients: Dict[str, int]
    output_id: str
    output_qty: int = 1


class CraftingSystem:
    def __init__(self) -> None:
        self.recipes: Dict[str, Recipe] = {}

    def register(self, recipe: Recipe) -> None:
        self.recipes[recipe.recipe_id] = recipe

    def can_craft(self, recipe_id: str, bag: Dict[str, int]) -> bool:
        rec = self.recipes.get(recipe_id)
        return rec is not None and all(bag.get(item, 0) >= qty for item, qty in rec.ingredients.items())

    def craft(self, recipe_id: str, bag: Dict[str, int]) -> bool:
        if not self.can_craft(recipe_id, bag):
            return False
        rec = self.recipes[recipe_id]
        for item, qty in rec.ingredients.items():
            bag[item] -= qty
        bag[rec.output_id] = bag.get(rec.output_id, 0) + max(1, rec.output_qty)
        return True


def run_smoke_test() -> None:
    cs = CraftingSystem()
    cs.register(Recipe("campfire", {"wood": 4, "stone": 2}, "campfire", 1))
    bag = {"wood": 5, "stone": 2}
    assert cs.craft("campfire", bag) and bag["wood"] == 1 and bag["campfire"] == 1
    assert not cs.craft("campfire", bag)
    print("OK: crafting_system")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
