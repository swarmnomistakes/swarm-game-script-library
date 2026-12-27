# Swarm Game Script Library | Kalman 1D Filter Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Initialize with process noise q and measurement noise r, then call update(measurement) each sample step.
#   2. Zero external dependencies and zero network calls.

class_name KalmanState
extends RefCounted

var estimate: float = 0.0
var error_cov: float = 1.0
var last_gain: float = 0.0
var last_innovation: float = 0.0

func _init(p_est: float = 0.0, p_cov: float = 1.0) -> void:
	estimate = p_est
	error_cov = maxf(0.000001, p_cov)

func normalized_innovation(measurement_var: float) -> float:
	return absf(last_innovation) / sqrt(maxf(0.000001, error_cov + measurement_var))
