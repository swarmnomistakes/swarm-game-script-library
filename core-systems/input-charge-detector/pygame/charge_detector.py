# Swarm Game Script Library | Directional Charge Detector (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Pass normalized stick or d-pad axes into update(x, y, dt) and check consume_charge_release(direction) for eight-way charge moves. A brief neutral input preserves an unfinished charge within the configured grace window.
#   2. Zero external dependencies and zero network calls.

import sys
from direction_quantizer import DirectionQuantizer


class ChargeDetector:
    """8-way directional hold-and-release charge move detector with neutral-cancel grace window."""

    def __init__(self, required_hold=0.55, release_window=0.2, threshold=0.35, neutral_grace=0.08):
        self.required_hold = max(0.05, float(required_hold))
        self.release_window = max(0.02, float(release_window))
        self.threshold = float(threshold)
        self.neutral_grace = max(0.0, float(neutral_grace))
        self._hold_dir = "neutral"
        self._hold_time = 0.0
        self._neutral_elapsed = 0.0
        self._ready = {}

    def update(self, x, y, dt):
        dt = max(0.0, float(dt))
        for d in list(self._ready.keys()):
            self._ready[d] -= dt
            if self._ready[d] <= 0.0:
                del self._ready[d]
        cur = DirectionQuantizer.to_sector_8(x, y, self.threshold)
        if cur == "neutral":
            if self._hold_dir != "neutral":
                if self._hold_time >= self.required_hold:
                    self._ready[self._hold_dir] = self.release_window
                    self._hold_dir = "neutral"
                    self._hold_time = 0.0
                    self._neutral_elapsed = 0.0
                else:
                    self._neutral_elapsed += dt
                    if self._neutral_elapsed > self.neutral_grace:
                        self._hold_dir = "neutral"
                        self._hold_time = 0.0
                        self._neutral_elapsed = 0.0
        elif cur == self._hold_dir:
            self._neutral_elapsed = 0.0
            self._hold_time += dt
        else:
            if self._hold_dir != "neutral" and self._hold_time >= self.required_hold:
                self._ready[self._hold_dir] = self.release_window
            self._hold_dir = cur
            self._hold_time = dt
            self._neutral_elapsed = 0.0
        return cur

    def consume_charge_release(self, direction):
        if direction in self._ready and self._ready[direction] > 0.0:
            del self._ready[direction]
            return True
        return False


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    cd = ChargeDetector(required_hold=0.5, release_window=0.2, neutral_grace=0.1)
    cd.update(1, 1, 0.3)
    cd.update(0, 0, 0.05)
    cd.update(1, 1, 0.25)
    cd.update(0, 0, 0.01)
    assert cd.consume_charge_release("up_right") is True
    assert cd.consume_charge_release("up_right") is False
    print("OK: ChargeDetector smoke test passed")
