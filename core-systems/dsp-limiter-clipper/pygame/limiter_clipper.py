# Swarm Game Script Library | Limiter and Soft Clipper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure ceiling dBFS and attack/release ms, then process mono samples or float buffers through process(sample).
#   2. Zero external dependencies and zero network calls.

import math
import sys
from gain_math import GainMath


class LimiterClipper:
    """Peak limiter with attack/release gain envelope and optional tanh soft clipper."""

    def __init__(self, sample_rate=44100, ceiling_db=-1.0, attack_ms=2.0, release_ms=60.0, drive=1.0, soft_clip=True):
        self.sample_rate = max(1, int(sample_rate))
        self.ceiling = GainMath.db_to_linear(ceiling_db)
        self.attack_coeff = math.exp(-1.0 / max(1.0, self.sample_rate * (attack_ms / 1000.0)))
        self.release_coeff = math.exp(-1.0 / max(1.0, self.sample_rate * (release_ms / 1000.0)))
        self.drive = max(0.1, float(drive))
        self.soft_clip = bool(soft_clip)
        self.envelope = 0.0

    def process(self, sample):
        x = float(sample) * self.drive
        if self.soft_clip:
            x = GainMath.soft_clip_tanh(x, 1.0)
        mag = abs(x)
        coeff = self.attack_coeff if mag > self.envelope else self.release_coeff
        self.envelope = coeff * self.envelope + (1.0 - coeff) * mag
        gain = 1.0 if self.envelope <= self.ceiling else (self.ceiling / max(1e-9, self.envelope))
        return max(-self.ceiling, min(self.ceiling, x * gain))


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    lim = LimiterClipper(sample_rate=44100, ceiling_db=-1.0, drive=2.5)
    out = [lim.process(0.95) for _ in range(256)]
    assert max(abs(v) for v in out) <= lim.ceiling + 1e-6
    print("OK dsp-limiter-clipper", round(out[-1], 4))
