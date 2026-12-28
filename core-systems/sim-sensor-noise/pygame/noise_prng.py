# Swarm Game Script Library | Sensor Noise Emulator Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Instantiate with a fixed seed and noise profile, then pass ground-truth readings into sample(ground_truth, dt).
#   2. Zero external dependencies and zero network calls.

import math


class NoisePrng:
    """Deterministic LCG PRNG with Box-Muller Gaussian sampling."""

    def __init__(self, seed=1337):
        self._state = (int(seed) & 0xFFFFFFFF) or 1

    def next_uniform(self):
        self._state = (1664525 * self._state + 1013904223) & 0xFFFFFFFF
        return (self._state + 1) / 4294967297.0

    def next_gaussian(self, mean=0.0, std=1.0):
        u1 = max(1e-12, self.next_uniform())
        u2 = self.next_uniform()
        z = math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * u2)
        return mean + z * std
