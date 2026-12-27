# Swarm Game Script Library | Limiter and Soft Clipper Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure ceiling dBFS and attack/release ms, then process mono samples or float buffers through process(sample).
#   2. Zero external dependencies and zero network calls.

import math


class GainMath:
    """Decibel conversion, soft-clip saturation curves, and RMS metering."""

    @staticmethod
    def db_to_linear(db):
        return math.pow(10.0, float(db) / 20.0)

    @staticmethod
    def linear_to_db(val):
        return 20.0 * math.log10(max(1e-9, abs(float(val))))

    @staticmethod
    def soft_clip_tanh(x, drive=1.0):
        return math.tanh(float(x) * max(0.01, float(drive)))

    @staticmethod
    def rms(samples):
        if not samples:
            return 0.0
        return math.sqrt(sum(float(s) * float(s) for s in samples) / len(samples))
