# Swarm Game Script Library | Delta State Compressor Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for delta_encoder.gd.

extends RefCounted
class_name DeltaQuantize

static func pack_float(value: float, step: float = 0.01) -> int:
	return roundi(value / maxf(0.0001, step))

static func unpack_float(packed: int, step: float = 0.01) -> float:
	return float(packed) * maxf(0.0001, step)
