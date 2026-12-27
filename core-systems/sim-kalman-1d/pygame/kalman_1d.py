# Swarm Game Script Library | Kalman 1D Filter (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Initialize with process noise q and measurement noise r, then call update(measurement) each sample step.
#   2. Zero external dependencies and zero network calls.

import sys
from kalman_state import KalmanState


class Kalman1D:
    """Scalar Kalman filter for denoising sensor streams and physics readings."""

    def __init__(self, process_var=0.01, measurement_var=0.25, initial_estimate=0.0, initial_cov=1.0):
        self.process_var = max(1e-9, float(process_var))
        self.measurement_var = max(1e-9, float(measurement_var))
        self.state = KalmanState(initial_estimate, initial_cov)

    def reset(self, estimate=0.0, error_cov=1.0):
        self.state = KalmanState(estimate, error_cov)

    def predict(self, control_delta=0.0):
        self.state.estimate += float(control_delta)
        self.state.error_cov += self.process_var
        return self.state.estimate

    def update(self, measurement, control_delta=0.0):
        self.predict(control_delta)
        innovation = float(measurement) - self.state.estimate
        gain = self.state.error_cov / (self.state.error_cov + self.measurement_var)
        self.state.estimate += gain * innovation
        self.state.error_cov = max(1e-9, (1.0 - gain) * self.state.error_cov)
        self.state.last_gain = gain
        self.state.last_innovation = innovation
        return self.state.estimate


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    kf = Kalman1D(process_var=0.02, measurement_var=0.5, initial_estimate=0.0)
    samples = [9.8, 10.4, 9.5, 10.2, 10.1, 9.9, 10.0, 10.1]
    out = [kf.update(s) for s in samples]
    assert abs(out[-1] - 10.0) < 0.5, f"Filter did not converge: {out}"
    print("OK sim-kalman-1d", round(out[-1], 3))
