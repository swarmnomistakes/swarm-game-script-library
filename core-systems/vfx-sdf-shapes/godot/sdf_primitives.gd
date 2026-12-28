# Swarm Game Script Library | 2D SDF Shape Math (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use sdf_primitives.gd alongside sdf_ops.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name SdfPrimitives

static func sd_circle(p: Vector2, r: float) -> float:
	return p.length() - r

static func sd_box(p: Vector2, half_size: Vector2) -> float:
	var d: Vector2 = p.abs() - half_size
	return Vector2(maxf(d.x, 0.0), maxf(d.y, 0.0)).length() + minf(maxf(d.x, d.y), 0.0)

static func rounded_box(p: Vector2, half_size: Vector2, radius: float) -> float:
	var r: float = maxf(0.0, radius)
	return sd_box(p, half_size - Vector2(r, r)) - r
