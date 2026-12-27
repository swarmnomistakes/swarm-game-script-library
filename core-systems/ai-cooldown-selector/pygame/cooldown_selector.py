# Swarm Game Script Library | Cooldown Weighted Selector (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Add choices with weight and cooldown duration, tick(dt) each frame, and call pick() to choose an eligible action.
#   2. Zero external dependencies and zero network calls.

import sys
from weighted_pool import WeightedPool


class CooldownSelector:
    """Deterministic weighted option selector with cooldown timers and repeat penalty."""

    def __init__(self, seed=2026, repeat_penalty=0.5):
        self.pool = WeightedPool(seed)
        self.repeat_penalty = max(0.0, min(1.0, float(repeat_penalty)))
        self.entries = []
        self.last_picked = None

    def add(self, name, weight=1.0, cooldown=0.0):
        self.entries.append({"name": str(name), "weight": max(0.0, float(weight)), "cooldown": max(0.0, float(cooldown)), "timer": 0.0})

    def tick(self, dt):
        dt = max(0.0, float(dt))
        for e in self.entries:
            e["timer"] = max(0.0, e["timer"] - dt)

    def pick(self):
        weights = []
        for e in self.entries:
            if e["timer"] > 0.0:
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
    sel = CooldownSelector(seed=7)
    sel.add("slash", weight=5.0, cooldown=2.0)
    sel.add("block", weight=1.0, cooldown=0.5)
    first = sel.pick()
    second = sel.pick()
    assert first is not None and second is not None
    sel.tick(2.5)
    assert all(e["timer"] == 0.0 for e in sel.entries)
    print("OK ai-cooldown-selector", first, second)
