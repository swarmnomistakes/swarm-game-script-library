# Swarm Game Script Library | Kalman 1D Filter Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Initialize with process noise q and measurement noise r, then call update(measurement) each sample step.
#   2. Zero external dependencies and zero network calls.

import math


class KalmanState:
    """Snapshot and covariance utilities for a 1D Kalman filter."""

    def __init__(self, estimate=0.0, error_cov=1.0, last_gain=0.0, last_innovation=0.0):
        self.estimate = float(estimate)
        self.error_cov = max(1e-9, float(error_cov))
        self.last_gain = float(last_gain)
        self.last_innovation = float(last_innovation)

    def normalized_innovation(self, measurement_var):
        denom = math.sqrt(max(1e-9, self.error_cov + float(measurement_var)))
        return abs(self.last_innovation) / denom

    def to_dict(self):
        return {
            "estimate": self.estimate,
            "error_cov": self.error_cov,
            "last_gain": self.last_gain,
            "last_innovation": self.last_innovation,
        }
