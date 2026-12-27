# Swarm Game Script Library | Status Effect Stacker (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use status_effect_tracker.py alongside effect_definition.py in your pygame project.
# 2. Run headless check: python3 status_effect_tracker.py --smoke-test

import sys


class StatusEffectTracker:
    def __init__(self):
        self._active = {}

    def apply(self, effect_id, duration, add_stacks=1, max_stacks=5):
        if effect_id not in self._active:
            self._active[effect_id] = {"time": duration, "stacks": min(add_stacks, max_stacks)}
        else:
            e = self._active[effect_id]
            e["time"] = max(e["time"], duration)
            e["stacks"] = min(max_stacks, e["stacks"] + add_stacks)

    def tick(self, dt):
        for k in list(self._active.keys()):
            self._active[k]["time"] -= dt
            if self._active[k]["time"] <= 0:
                del self._active[k]

    def get_stacks(self, effect_id):
        return self._active[effect_id]["stacks"] if effect_id in self._active else 0


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    st = StatusEffectTracker()
    st.apply("haste", 3.0, 2, 5)
    st.apply("haste", 2.0, 2, 5)
    assert st.get_stacks("haste") == 4
    print("status_effect_tracker smoke test ok")
