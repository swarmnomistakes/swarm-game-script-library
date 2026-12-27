# Swarm Game Script Library | Limiter and Soft Clipper Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure ceiling dBFS and attack/release ms, then process mono samples or float buffers through process(sample).
#   2. Zero external dependencies and zero network calls.

class_name GainMath
extends RefCounted

static func db_to_linear(db: float) -> float:
	return pow(10.0, db / 20.0)

static func soft_clip_tanh(x: float, drive: float = 1.0) -> float:
	return tanh(x * maxf(0.01, drive))
