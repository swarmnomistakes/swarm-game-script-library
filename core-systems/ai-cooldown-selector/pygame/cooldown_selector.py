# Swarm Game Script Library | Cooldown Weighted Selector (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Add choices with add(name, weight, cooldown, predicate), change them with set_weight(name, weight) and set_predicate(name, predicate), call tick(dt) each frame, and call pick() to choose an eligible action.
#   2. Zero external dependencies and zero network calls.

import sys
from weighted_pool import WeightedPool


class CooldownSelector:
    """Deterministic weighted option selector with dynamic weights, eligibility predicates, cooldowns, and repeat penalty."""

    def __init__(self, seed=2026, repeat_penalty=0.5):
        self.pool = WeightedPool(seed)
        self.repeat_penalty = max(0.0, min(1.0, float(repeat_penalty)))
        self.entries = []
        self.last_picked = None

    def add(self, name, weight=1.0, cooldown=0.0, predicate=None):
        self.entries.append({
            "name": str(name),
            "weight": max(0.0, float(weight)),
            "cooldown": max(0.0, float(cooldown)),
            "timer": 0.0,
            "predicate": predicate,
        })

    def set_weight(self, name, weight):
        for e in self.entries:
            if e["name"] == str(name):
                e["weight"] = max(0.0, float(weight))
                return True
        return False

    def set_predicate(self, name, predicate):
        for e in self.entries:
            if e["name"] == str(name):
                e["predicate"] = predicate
                return True
        return False

    def tick(self, dt):
        dt = max(0.0, float(dt))
        for e in self.entries:
            if e["timer"] > 0.0:
                e["timer"] = max(0.0, e["timer"] - dt)

    def pick(self):
        weights = []
        for e in self.entries:
            eligible = e["timer"] <= 0.0 and e["weight"] > 0.0
            if eligible and callable(e["predicate"]):
                eligible = bool(e["predicate"]())
            if not eligible:
                weights.append(0.0)
            else:
                w = e["weight"] * (self.repeat_penalty if e["name"] == self.last_picked else 1.0)
                weights.append(w)
        idx = self.pool.pick_index(weights)
        if idx < 0:
            return None
        chosen = self.entries[idx]
        chosen["timer"] = chosen["cooldown"]
        self.last_picked = chosen["name"]
        return chosen["name"]


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    s = CooldownSelector(seed=7)
    s.add("A", 1.0, 0.0)
    s.add("B", 1.0, 0.0)
    s.set_weight("A", 0.0)
    assert all(s.pick() == "B" for _ in range(5))
    print("OK: CooldownSelector smoke test passed")
