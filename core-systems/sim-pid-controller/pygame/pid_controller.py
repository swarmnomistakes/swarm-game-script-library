# Swarm Game Script Library | PID Controller (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure Kp, Ki, Kd gains, output limits, and optional setpoint ramping, then call update(setpoint, measurement, dt) each fixed tick. Call reset() to restore the initial state.
#   2. Zero external dependencies and zero network calls.

import sys
from pid_gains import PidGains


class PidController:
    """Closed-loop PID controller with anti-windup, filtered derivative on measurement, and optional setpoint ramping."""

    def __init__(self, gains=None, integral_limit=10.0, derivative_alpha=0.25, setpoint_ramp_rate=None, initial_setpoint=0.0):
        self.gains = gains if gains is not None else PidGains()
        self.integral_limit = max(0.0, float(integral_limit))
        self.derivative_alpha = max(0.0, min(1.0, float(derivative_alpha)))
        self.setpoint_ramp_rate = None if setpoint_ramp_rate is None else max(0.0, float(setpoint_ramp_rate))
        self.initial_setpoint = float(initial_setpoint)
        self.reset()

    def reset(self):
        self._integral = 0.0
        self._prev_measurement = None
        self._filtered_derivative = 0.0
        self.effective_setpoint = self.initial_setpoint
        self.last_output = 0.0

    def _ramp_setpoint(self, target, dt):
        target = float(target)
        if self.setpoint_ramp_rate is None or self.setpoint_ramp_rate <= 0.0:
            self.effective_setpoint = target
            return target
        max_step = self.setpoint_ramp_rate * dt
        diff = target - self.effective_setpoint
        if abs(diff) <= max_step:
            self.effective_setpoint = target
        else:
            self.effective_setpoint += max_step if diff > 0.0 else -max_step
        return self.effective_setpoint

    def update(self, setpoint, measurement, dt):
        dt = max(1e-6, float(dt))
        sp = self._ramp_setpoint(setpoint, dt)
        meas = float(measurement)
        error = sp - meas
        p_term = self.gains.kp * error
        self._integral = max(-self.integral_limit, min(self.integral_limit, self._integral + error * dt))
        i_term = self.gains.ki * self._integral
        if self._prev_measurement is None:
            raw_d = 0.0
        else:
            raw_d = -(meas - self._prev_measurement) / dt
        self._prev_measurement = meas
        self._filtered_derivative += self.derivative_alpha * (raw_d - self._filtered_derivative)
        d_term = self.gains.kd * self._filtered_derivative
        self.last_output = self.gains.clamp_output(p_term + i_term + d_term)
        return self.last_output


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    pid = PidController(PidGains(1.0, 0.0, 0.0, -100.0, 100.0), setpoint_ramp_rate=2.0, initial_setpoint=0.0)
    pid.update(10.0, 0.0, 1.0)
    assert abs(pid.effective_setpoint - 2.0) < 1e-6
    print("OK: PidController smoke test passed")
