# Swarm Game Script Library | PID Controller (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure Kp, Ki, Kd gains, output limits, and optional setpoint ramping, then call update(setpoint, measurement, dt) each fixed tick. Call reset() to restore the initial state.
#   2. Zero external dependencies and zero network calls.

class_name PidController
extends RefCounted

var gains: PidGains = PidGains.new()
var integral_limit: float = 10.0
var derivative_alpha: float = 0.25
var setpoint_ramp_rate: float = 0.0
var initial_setpoint: float = 0.0
var effective_setpoint: float = 0.0
var _integral: float = 0.0
var _has_prev: bool = false
var _prev_measurement: float = 0.0
var _filtered_derivative: float = 0.0
var last_output: float = 0.0

func _init(p_gains: PidGains = null, p_int_limit: float = 10.0, p_d_alpha: float = 0.25, p_ramp_rate: float = 0.0) -> void:
	gains = p_gains if p_gains != null else PidGains.new()
	integral_limit = maxf(0.0, p_int_limit)
	derivative_alpha = clampf(p_d_alpha, 0.0, 1.0)
	setpoint_ramp_rate = maxf(0.0, p_ramp_rate)

func reset() -> void:
	_integral = 0.0
	_has_prev = false
	_prev_measurement = 0.0
	_filtered_derivative = 0.0
	effective_setpoint = initial_setpoint
	last_output = 0.0

func update(setpoint: float, measurement: float, dt: float) -> float:
	if dt <= 0.0:
		return last_output
	var d: float = dt
	if setpoint_ramp_rate > 0.0:
		effective_setpoint = move_toward(effective_setpoint, setpoint, setpoint_ramp_rate * d)
	else:
		effective_setpoint = setpoint
	var err: float = effective_setpoint - measurement
	_integral = clampf(_integral + err * d, -integral_limit, integral_limit)
	var raw_d: float = -(measurement - _prev_measurement) / d if _has_prev else 0.0
	_prev_measurement = measurement
	_has_prev = true
	_filtered_derivative += derivative_alpha * (raw_d - _filtered_derivative)
	last_output = gains.clamp_output(gains.kp * err + gains.ki * _integral + gains.kd * _filtered_derivative)
	return last_output
