# Swarm Game Script Library | Cooldown Weighted Selector Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Add choices with add(name, weight, cooldown, predicate), change them with set_weight(name, weight) and set_predicate(name, predicate), call tick(dt) each frame, and call pick() to choose an eligible action.
#   2. Zero external dependencies and zero network calls.

class WeightedPool:
    """Deterministic LCG helper and cumulative weight pick utility."""

    def __init__(self, seed=2026):
        self._state = (int(seed) & 0xFFFFFFFF) or 1

    def next_unit(self):
        self._state = (1664525 * self._state + 1013904223) & 0xFFFFFFFF
        return self._state / 4294967296.0

    def pick_index(self, weights):
        total = sum(max(0.0, float(w)) for w in weights)
        if total <= 0.0:
            return -1
        target = self.next_unit() * total
        acc = 0.0
        for i, w in enumerate(weights):
            acc += max(0.0, float(w))
            if acc >= target and float(w) > 0.0:
                return i
        return len(weights) - 1
