# Swarm Game Script Library | Sensor Noise Emulator (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Instantiate with a fixed seed and noise profile, then pass ground-truth readings into sample_value(ground_truth, dt).
#   2. Zero external dependencies and zero network calls.

class_name SensorNoise
extends RefCounted

var prng: NoisePrng
var std_dev: float = 0.05
var drift_rate: float = 0.0
var dropout_prob: float = 0.0
var step_size: float = 0.0
var min_val: float = -1000000.0
var max_val: float = 1000000.0
var bias: float = 0.0

func _init(seed_value: int = 1337, p_std: float = 0.05) -> void:
	prng = NoisePrng.new(seed_value)
	std_dev = maxf(0.0, p_std)

func sample_value(ground_truth: float, dt: float = 0.01) -> Variant:
	bias += drift_rate * dt
	if dropout_prob > 0.0 and prng.next_uniform() < dropout_prob:
		return null
	var v: float = ground_truth + bias + prng.next_gaussian(0.0, std_dev)
	if step_size > 0.0:
		v = round(v / step_size) * step_size
	return clampf(v, min_val, max_val)
