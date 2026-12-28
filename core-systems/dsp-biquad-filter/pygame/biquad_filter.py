# Swarm Game Script Library | Biquad Filter Math (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure the filter with configure(mode, cutoff_hz, q, sample_rate), then pass PCM samples through process(x).
#   2. Zero external dependencies and zero network calls.

import sys
from biquad_coeffs import BiquadCoeffs


class BiquadFilter:
    """Transposed Direct Form II biquad filter for real-time PCM samples."""

    def __init__(self, mode="lowpass", cutoff_hz=1200.0, q=0.707, sample_rate=44100):
        self.mode = mode
        self.cutoff_hz = cutoff_hz
        self.q = q
        self.sample_rate = sample_rate
        self.z1 = 0.0
        self.z2 = 0.0
        self.configure(mode, cutoff_hz, q, sample_rate)

    def configure(self, mode, cutoff_hz, q, sample_rate):
        self.mode = mode
        self.cutoff_hz = float(cutoff_hz)
        self.q = float(q)
        self.sample_rate = float(sample_rate)
        self.b0, self.b1, self.b2, self.a1, self.a2 = BiquadCoeffs.compute(mode, cutoff_hz, q, sample_rate)

    def reset(self):
        self.z1 = 0.0
        self.z2 = 0.0

    def process(self, x):
        x = float(x)
        y = self.b0 * x + self.z1
        self.z1 = self.b1 * x - self.a1 * y + self.z2
        self.z2 = self.b2 * x - self.a2 * y
        return y


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    flt = BiquadFilter("lowpass", 1000.0, 0.707, 44100)
    vals = [flt.process(1.0 if i == 0 else 0.0) for i in range(64)]
    assert abs(sum(vals)) > 0.0 and max(abs(v) for v in vals) < 2.0
    print("OK dsp-biquad-filter", round(vals[0], 4))
