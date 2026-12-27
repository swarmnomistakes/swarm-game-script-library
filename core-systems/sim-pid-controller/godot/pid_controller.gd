# Swarm Game Script Library | PID Controller (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure Kp, Ki, Kd gains and output limits, then call update(setpoint, measurement, dt) each fixed tick.
#   2. Zero external dependencies and zero network calls.

class_name PidController
extends RefCounted

var gains: PidGains
var integral_limit: float = 10.0
var derivative_alpha: float = 0.25
var _integral: float = 0.0
var _has_prev: bool = false
var _prev_measurement: float = 0.0
var _filtered_d: float = 0.0
var last_output: float = 0.0

func _init(p_gains: PidGains = null, p_int_limit: float = 10.0, p_d_alpha: float = 0.25) -> void:
	gains = p_gains if p_gains != null else PidGains.new()
	integral_limit = maxf(0.0, p_int_limit)
	derivative_alpha = clampf(p_d_alpha, 0.0, 1.0)

func reset() -> void:
	_integral = 0.0
	_has_prev = false
	_prev_measurement = 0.0
	_filtered_d = 0.0
	last_output = 0.0

func update(setpoint: float, measurement: float, dt: float) -> float:
	if dt <= 0.0:
		return last_output
	var err: float = setpoint - measurement
	_integral = clampf(_integral + err * dt, -integral_limit, integral_limit)
	var raw_d: float = 0.0
	if _has_prev:
		raw_d = -(measurement - _prev_measurement) / dt
	_prev_measurement = measurement
	_has_prev = true
	_filtered_d = (1.0 - derivative_alpha) * _filtered_d + derivative_alpha * raw_d
	var raw_out: float = gains.kp * err + gains.ki * _integral + gains.kd * _filtered_d
	last_output = gains.clamp_output(raw_out)
	return last_output
