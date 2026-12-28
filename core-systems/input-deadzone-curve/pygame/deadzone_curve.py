# Swarm Game Script Library | Analog Deadzone Curve (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure inner/outer deadzone, exponent, and radial or axial mode, then pass raw stick coordinates into process(raw_x, raw_y, dt).
#   2. Zero external dependencies and zero network calls.

import math
import sys
from stick_math import StickMath


class DeadzoneCurve:
    """Analog stick radial/axial deadzone, exponent shaping, and slew-rate smoothing processor."""

    def __init__(self, inner=0.15, outer=0.95, exponent=1.5, digital_threshold=0.65, smoothing=12.0, mode="radial"):
        self.inner = max(0.0, min(0.9, float(inner)))
        self.outer = max(self.inner + 0.05, min(1.0, float(outer)))
        self.exponent = max(0.1, float(exponent))
        self.digital_threshold = max(0.1, min(1.0, float(digital_threshold)))
        self.smoothing = max(0.0, float(smoothing))
        self.mode = "axial" if mode == "axial" else "radial"
        self.x = 0.0
        self.y = 0.0

    def process(self, raw_x, raw_y, dt=0.016):
        if self.mode == "axial":
            dx, dy = StickMath.apply_axial_deadzone(raw_x, raw_y, self.inner, self.outer)
            cx = math.copysign(math.pow(abs(dx), self.exponent), dx) if dx != 0.0 else 0.0
            cy = math.copysign(math.pow(abs(dy), self.exponent), dy) if dy != 0.0 else 0.0
        else:
            dx, dy = StickMath.apply_radial_deadzone(raw_x, raw_y, self.inner, self.outer)
            cx, cy = StickMath.apply_exponent(dx, dy, self.exponent)
        if self.smoothing > 0.0 and dt > 0.0:
            alpha = 1.0 - math.exp(-self.smoothing * float(dt))
            self.x += (cx - self.x) * alpha
            self.y += (cy - self.y) * alpha
        else:
            self.x, self.y = cx, cy
        return {"x": self.x, "y": self.y, "magnitude": math.hypot(self.x, self.y), "digital": math.hypot(self.x, self.y) >= self.digital_threshold}


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    ax = DeadzoneCurve(inner=0.15, smoothing=0.0, mode="axial")
    r = ax.process(0.1, 0.8)
    assert r["x"] == 0.0 and r["y"] > 0.0
    print("OK: DeadzoneCurve smoke test passed")
