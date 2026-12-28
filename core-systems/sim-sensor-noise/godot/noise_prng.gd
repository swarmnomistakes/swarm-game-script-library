# Swarm Game Script Library | Sensor Noise Emulator Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Instantiate with a fixed seed and noise profile, then pass ground-truth readings into sample_value(ground_truth, dt).
#   2. Zero external dependencies and zero network calls.

class_name NoisePrng
extends RefCounted

var _state: int = 1337

func _init(seed_value: int = 1337) -> void:
	_state = (seed_value & 0xFFFFFFFF)
	if _state == 0:
		_state = 1

func next_uniform() -> float:
	_state = (1664525 * _state + 1013904223) & 0xFFFFFFFF
	return float(_state + 1) / 4294967297.0

func next_gaussian(mean: float = 0.0, std_dev: float = 1.0) -> float:
	var u1: float = maxf(0.0000001, next_uniform())
	var u2: float = next_uniform()
	return mean + sqrt(-2.0 * log(u1)) * cos(TAU * u2) * std_dev
