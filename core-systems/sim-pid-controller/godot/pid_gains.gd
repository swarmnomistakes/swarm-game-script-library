# Swarm Game Script Library | PID Controller Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure Kp, Ki, Kd gains, output limits, and optional setpoint ramping, then call update(setpoint, measurement, dt) each fixed tick. Call reset() to restore the initial state.
#   2. Zero external dependencies and zero network calls.

class_name PidGains
extends RefCounted

var kp: float = 1.0
var ki: float = 0.0
var kd: float = 0.0
var out_min: float = -1.0
var out_max: float = 1.0

func _init(p_kp: float = 1.0, p_ki: float = 0.0, p_kd: float = 0.0, p_min: float = -1.0, p_max: float = 1.0) -> void:
	kp = maxf(0.0, p_kp)
	ki = maxf(0.0, p_ki)
	kd = maxf(0.0, p_kd)
	out_min = p_min
	out_max = maxf(p_min, p_max)

func clamp_output(value: float) -> float:
	return clampf(value, out_min, out_max)

func is_valid() -> bool:
	return kp >= 0.0 and ki >= 0.0 and kd >= 0.0 and out_max >= out_min
