# Swarm Game Script Library | PID Controller Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure Kp, Ki, Kd gains, output limits, and optional setpoint ramping, then call update(setpoint, measurement, dt) each fixed tick. Call reset() to restore the initial state.
#   2. Zero external dependencies and zero network calls.

class PidGains:
    """Validated PID gain profile and step-response metrics."""

    def __init__(self, kp=1.0, ki=0.0, kd=0.0, out_min=-1.0, out_max=1.0):
        self.kp = max(0.0, float(kp))
        self.ki = max(0.0, float(ki))
        self.kd = max(0.0, float(kd))
        self.out_min = float(out_min)
        self.out_max = float(max(out_min, out_max))

    def clamp_output(self, value):
        return max(self.out_min, min(self.out_max, float(value)))

    def is_valid(self):
        return self.kp >= 0.0 and self.ki >= 0.0 and self.kd >= 0.0 and self.out_max >= self.out_min

    @staticmethod
    def step_metrics(samples, target):
        if not samples:
            return {"overshoot": 0.0, "steady_error": 0.0, "peak": 0.0}
        peak = max(samples)
        overshoot = max(0.0, peak - target)
        return {"overshoot": overshoot, "steady_error": target - samples[-1], "peak": peak}
