# Swarm Game Script Library | Kalman 1D Filter (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Initialize with process noise q and measurement noise r, then call update(measurement) each sample step.
#   2. Zero external dependencies and zero network calls.

class_name Kalman1D
extends RefCounted

var process_var: float = 0.01
var measurement_var: float = 0.25
var state: KalmanState

func _init(p_q: float = 0.01, p_r: float = 0.25, p_init: float = 0.0, p_cov: float = 1.0) -> void:
	process_var = maxf(0.000001, p_q)
	measurement_var = maxf(0.000001, p_r)
	state = KalmanState.new(p_init, p_cov)

func predict(control_delta: float = 0.0) -> float:
	state.estimate += control_delta
	state.error_cov += process_var
	return state.estimate

func update(measurement: float, control_delta: float = 0.0) -> float:
	predict(control_delta)
	var innovation: float = measurement - state.estimate
	var gain: float = state.error_cov / (state.error_cov + measurement_var)
	state.estimate += gain * innovation
	state.error_cov = maxf(0.000001, (1.0 - gain) * state.error_cov)
	state.last_gain = gain
	state.last_innovation = innovation
	return state.estimate
