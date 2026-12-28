# Swarm Game Script Library | Limiter and Soft Clipper Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure the ceiling and attack/release times, select tanh or cubic clipping, then pass each mono sample through process(sample).
#   2. Zero external dependencies and zero network calls.

class_name GainMath
extends RefCounted

static func db_to_linear(db: float) -> float:
	return pow(10.0, db / 20.0)

static func linear_to_db(val: float) -> float:
	return 20.0 * log(maxf(1e-9, absf(val))) / log(10.0)

static func soft_clip_tanh(x: float, drive: float = 1.0) -> float:
	return tanh(x * maxf(0.01, drive))

static func soft_clip_cubic(x: float, drive: float = 1.0) -> float:
	var u: float = clampf(x * maxf(0.01, drive), -1.0, 1.0)
	return 1.5 * (u - (u * u * u) / 3.0)

static func rms(samples: PackedFloat32Array) -> float:
	if samples.is_empty():
		return 0.0
	var s: float = 0.0
	for v in samples:
		s += v * v
	return sqrt(s / float(samples.size()))
