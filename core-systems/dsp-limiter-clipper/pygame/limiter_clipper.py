# Swarm Game Script Library | Limiter and Soft Clipper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure the ceiling and attack/release times, select tanh or cubic clipping, then pass each mono sample through process(sample).
#   2. Zero external dependencies and zero network calls.

import math
import sys
from gain_math import GainMath


class LimiterClipper:
    """Peak limiter with attack/release gain envelope and selectable tanh or cubic soft clipper."""

    def __init__(self, sample_rate=44100, ceiling_db=-1.0, attack_ms=2.0, release_ms=60.0, drive=1.0, soft_clip=True, clip_mode="tanh"):
        self.sample_rate = max(1, int(sample_rate))
        self.ceiling = GainMath.db_to_linear(ceiling_db)
        self.attack_coeff = math.exp(-1.0 / max(1.0, self.sample_rate * (attack_ms / 1000.0)))
        self.release_coeff = math.exp(-1.0 / max(1.0, self.sample_rate * (release_ms / 1000.0)))
        self.drive = max(0.1, float(drive))
        self.soft_clip = bool(soft_clip)
        self.clip_mode = "cubic" if clip_mode == "cubic" else "tanh"
        self.envelope = 0.0

    def process(self, sample):
        x = float(sample)
        if self.soft_clip:
            if self.clip_mode == "cubic":
                x = GainMath.soft_clip_cubic(x, self.drive)
            else:
                x = GainMath.soft_clip_tanh(x, self.drive)
        peak = abs(x)
        coeff = self.attack_coeff if peak > self.envelope else self.release_coeff
        self.envelope = coeff * self.envelope + (1.0 - coeff) * peak
        gain = 1.0 if self.envelope <= self.ceiling or self.envelope <= 1e-9 else (self.ceiling / self.envelope)
        return max(-self.ceiling, min(self.ceiling, x * gain))


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    lc = LimiterClipper(clip_mode="cubic")
    assert abs(lc.process(10.0)) <= lc.ceiling + 1e-9
    print("OK: LimiterClipper smoke test passed")
