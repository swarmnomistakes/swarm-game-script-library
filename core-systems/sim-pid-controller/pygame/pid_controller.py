# Swarm Game Script Library | PID Controller (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure Kp, Ki, Kd gains and output limits, then call update(setpoint, measurement, dt) each fixed tick.
#   2. Zero external dependencies and zero network calls.

import sys
from pid_gains import PidGains


class PidController:
    """Closed-loop PID controller with anti-windup and filtered derivative on measurement."""

    def __init__(self, gains=None, integral_limit=10.0, derivative_alpha=0.25):
        self.gains = gains if gains is not None else PidGains()
        self.integral_limit = max(0.0, float(integral_limit))
        self.derivative_alpha = max(0.0, min(1.0, float(derivative_alpha)))
        self.reset()

    def reset(self):
        self._integral = 0.0
        self._prev_measurement = None
        self._filtered_derivative = 0.0
        self.last_output = 0.0

    def update(self, setpoint, measurement, dt):
        dt = float(dt)
        if dt <= 0.0:
            return self.last_output
        error = float(setpoint) - float(measurement)
        self._integral += error * dt
        self._integral = max(-self.integral_limit, min(self.integral_limit, self._integral))
        if self._prev_measurement is None:
            raw_d = 0.0
        else:
            raw_d = -(float(measurement) - self._prev_measurement) / dt
        self._prev_measurement = float(measurement)
        a = self.derivative_alpha
        self._filtered_derivative = (1.0 - a) * self._filtered_derivative + a * raw_d
        raw_out = (
            self.gains.kp * error
            + self.gains.ki * self._integral
            + self.gains.kd * self._filtered_derivative
        )
        self.last_output = self.gains.clamp_output(raw_out)
        return self.last_output


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    ctrl = PidController(PidGains(kp=2.0, ki=0.1, kd=0.1, out_min=-10.0, out_max=10.0))
    pos = 0.0
    hist = []
    for _ in range(300):
        u = ctrl.update(10.0, pos, 0.02)
        pos += u * 0.02
        hist.append(pos)
    metrics = PidGains.step_metrics(hist, 10.0)
    assert abs(metrics["steady_error"]) < 0.5, f"Unexpected error: {metrics}"
    print("OK sim-pid-controller", round(pos, 3))
