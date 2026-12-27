# Swarm Game Script Library | Analog Deadzone Curve (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure inner/outer deadzone and exponent, then pass raw (x, y) stick coordinates into process(x, y, dt).
#   2. Zero external dependencies and zero network calls.

import sys
from stick_math import StickMath


class DeadzoneCurve:
    """Analog stick deadzone, exponent shaping, and slew-rate smoothing processor."""

    def __init__(self, inner=0.15, outer=0.95, exponent=1.5, digital_threshold=0.65, smoothing=12.0):
        self.inner = max(0.0, min(0.9, float(inner)))
        self.outer = max(self.inner + 0.05, min(1.0, float(outer)))
        self.exponent = max(0.1, float(exponent))
        self.digital_threshold = max(0.1, min(1.0, float(digital_threshold)))
        self.smoothing = max(0.0, float(smoothing))
        self.x = 0.0
        self.y = 0.0

    def process(self, raw_x, raw_y, dt=0.016):
        dx, dy = StickMath.apply_radial_deadzone(raw_x, raw_y, self.inner, self.outer)
        cx, cy = StickMath.apply_exponent(dx, dy, self.exponent)
        if self.smoothing > 0.0 and dt > 0.0:
            alpha = min(1.0, self.smoothing * float(dt))
            self.x += (cx - self.x) * alpha
            self.y += (cy - self.y) * alpha
        else:
            self.x, self.y = cx, cy
        return {
            "x": self.x,
            "y": self.y,
            "left": self.x <= -self.digital_threshold,
            "right": self.x >= self.digital_threshold,
            "up": self.y >= self.digital_threshold,
            "down": self.y <= -self.digital_threshold,
        }


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    dz = DeadzoneCurve(inner=0.15, outer=0.95, exponent=1.5, smoothing=0.0)
    zero = dz.process(0.05, 0.05)
    full = dz.process(1.0, 0.0)
    assert zero["x"] == 0.0 and zero["y"] == 0.0
    assert full["right"] is True and abs(full["x"] - 1.0) < 1e-6
    print("OK input-deadzone-curve", full["x"])
