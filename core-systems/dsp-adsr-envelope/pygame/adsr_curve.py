# Swarm Game Script Library | ADSR Envelope Generator Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Call trigger() on note-on, gate_off() on note-off, and step() once per audio sample to obtain gain in [0, 1].
#   2. Zero external dependencies and zero network calls.

import math


class AdsrCurve:
    """Curve timing and exponential coefficient helpers for ADSR envelopes."""

    @staticmethod
    def time_to_coeff(seconds, sample_rate, target_ratio=0.0001):
        samples = max(1.0, float(seconds) * float(sample_rate))
        return math.exp(-math.log((1.0 + target_ratio) / target_ratio) / samples)

    @staticmethod
    def db_to_linear(db):
        return math.pow(10.0, float(db) / 20.0)

    @staticmethod
    def linear_step(current, target, seconds, sample_rate):
        samples = max(1.0, float(seconds) * float(sample_rate))
        delta = 1.0 / samples
        if current < target:
            return min(target, current + delta)
        return max(target, current - delta)
