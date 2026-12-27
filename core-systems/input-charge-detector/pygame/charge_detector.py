# Swarm Game Script Library | Directional Charge Detector (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Pass normalized stick or d-pad axes into update(x, y, dt) and check consume_charge_release(direction) for specials.
#   2. Zero external dependencies and zero network calls.

import sys
from direction_quantizer import DirectionQuantizer


class ChargeDetector:
    """Directional hold-and-release charge move detector."""

    def __init__(self, required_hold=0.55, release_window=0.2, threshold=0.35):
        self.required_hold = max(0.05, float(required_hold))
        self.release_window = max(0.02, float(release_window))
        self.threshold = float(threshold)
        self._hold_dir = "neutral"
        self._hold_time = 0.0
        self._ready = {}

    def update(self, x, y, dt):
        dt = max(0.0, float(dt))
        cur = DirectionQuantizer.to_cardinal(x, y, self.threshold)
        if cur == self._hold_dir and cur != "neutral":
            self._hold_time += dt
        else:
            if self._hold_time >= self.required_hold and self._hold_dir != "neutral":
                self._ready[self._hold_dir] = self.release_window
            self._hold_dir = cur
            self._hold_time = dt if cur != "neutral" else 0.0
        for k in list(self._ready.keys()):
            self._ready[k] -= dt
            if self._ready[k] <= 0.0:
                del self._ready[k]

    def consume_charge_release(self, direction):
        k = str(direction)
        if k in self._ready:
            del self._ready[k]
            return True
        return False


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    cd = ChargeDetector(required_hold=0.5, release_window=0.25)
    for _ in range(30):
        cd.update(-1.0, 0.0, 0.02)
    cd.update(1.0, 0.0, 0.02)
    assert cd.consume_charge_release("left") is True
    assert cd.consume_charge_release("left") is False
    print("OK input-charge-detector")
