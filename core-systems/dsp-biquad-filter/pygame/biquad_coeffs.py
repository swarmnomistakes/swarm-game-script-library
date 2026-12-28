# Swarm Game Script Library | Biquad Filter Math Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure the filter with configure(mode, cutoff_hz, q, sample_rate), then pass PCM samples through process(x).
#   2. Zero external dependencies and zero network calls.

import math


class BiquadCoeffs:
    """RBJ audio EQ cookbook coefficient calculator for biquad filters."""

    @staticmethod
    def compute(mode, cutoff_hz, q, sample_rate):
        sr = max(1.0, float(sample_rate))
        fc = max(10.0, min(sr * 0.45, float(cutoff_hz)))
        q_val = max(0.1, float(q))
        w0 = 2.0 * math.pi * fc / sr
        cos_w = math.cos(w0)
        alpha = math.sin(w0) / (2.0 * q_val)
        if mode == "highpass":
            b0, b1, b2 = (1.0 + cos_w) * 0.5, -(1.0 + cos_w), (1.0 + cos_w) * 0.5
        elif mode == "bandpass":
            b0, b1, b2 = alpha, 0.0, -alpha
        elif mode == "notch":
            b0, b1, b2 = 1.0, -2.0 * cos_w, 1.0
        else:
            b0, b1, b2 = (1.0 - cos_w) * 0.5, 1.0 - cos_w, (1.0 - cos_w) * 0.5
        a0 = 1.0 + alpha
        a1 = -2.0 * cos_w
        a2 = 1.0 - alpha
        inv = 1.0 / a0
        return (b0 * inv, b1 * inv, b2 * inv, a1 * inv, a2 * inv)
