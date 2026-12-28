# Swarm Game Script Library | Sensor Noise Emulator (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Instantiate with a fixed seed and noise profile, then pass ground-truth readings into sample(ground_truth, dt).
#   2. Zero external dependencies and zero network calls.

import sys
from noise_prng import NoisePrng


class SensorNoise:
    """Deterministic sensor emulator adding Gaussian noise, bias drift, dropout, and quantization."""

    def __init__(self, seed=1337, std_dev=0.05, drift_rate=0.0, dropout_prob=0.0, step_size=0.0, min_val=-1e9, max_val=1e9):
        self.prng = NoisePrng(seed)
        self.std_dev = max(0.0, float(std_dev))
        self.drift_rate = float(drift_rate)
        self.dropout_prob = max(0.0, min(1.0, float(dropout_prob)))
        self.step_size = max(0.0, float(step_size))
        self.min_val = float(min_val)
        self.max_val = float(max(min_val, max_val))
        self.bias = 0.0

    def sample(self, ground_truth, dt=0.01):
        self.bias += self.drift_rate * float(dt)
        if self.dropout_prob > 0.0 and self.prng.next_uniform() < self.dropout_prob:
            return None
        val = float(ground_truth) + self.bias + self.prng.next_gaussian(0.0, self.std_dev)
        if self.step_size > 0.0:
            val = round(val / self.step_size) * self.step_size
        return max(self.min_val, min(self.max_val, val))


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    s1 = SensorNoise(seed=42, std_dev=0.1, step_size=0.01, min_val=-5.0, max_val=5.0)
    s2 = SensorNoise(seed=42, std_dev=0.1, step_size=0.01, min_val=-5.0, max_val=5.0)
    a = [s1.sample(1.0, 0.02) for _ in range(10)]
    b = [s2.sample(1.0, 0.02) for _ in range(10)]
    assert a == b, "Seeded noise must be deterministic"
    print("OK sim-sensor-noise", a[0])
