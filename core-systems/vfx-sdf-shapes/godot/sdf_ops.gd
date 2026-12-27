# Swarm Game Script Library | 2D SDF Shape Math Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for sdf_primitives.gd.

extends RefCounted
class_name SdfOps

static func smooth_union(d1: float, d2: float, k: float) -> float:
	var kk: float = maxf(0.0001, k)
	var h: float = clampf(0.5 + 0.5 * (d2 - d1) / kk, 0.0, 1.0)
	return lerpf(d2, d1, h) - kk * h * (1.0 - h)
