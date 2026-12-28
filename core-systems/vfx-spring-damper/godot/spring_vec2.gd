# Swarm Game Script Library | Critical Spring Damper Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for spring_damper.gd.

extends RefCounted
class_name SpringVec2

static func step_vec2(pos: Vector2, target: Vector2, vel: Vector2, smooth_time: float, dt: float) -> Dictionary:
	var sx: Vector2 = SpringDamper.step(pos.x, target.x, vel.x, smooth_time, dt)
	var sy: Vector2 = SpringDamper.step(pos.y, target.y, vel.y, smooth_time, dt)
	return {"pos": Vector2(sx.x, sy.x), "vel": Vector2(sx.y, sy.y)}

static func settle_check(pos: Vector2, target: Vector2, vel: Variant = null, pos_eps: float = 0.001, vel_eps: float = 0.01) -> bool:
	# Preserve the original three-argument call, where the third argument was a position tolerance.
	if typeof(vel) == TYPE_FLOAT or typeof(vel) == TYPE_INT:
		return pos.distance_to(target) <= float(vel)
	var velocity: Vector2 = Vector2.ZERO if vel == null else vel
	return pos.distance_to(target) <= pos_eps and velocity.length() <= vel_eps
