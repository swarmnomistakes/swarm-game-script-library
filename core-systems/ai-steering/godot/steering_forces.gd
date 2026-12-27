# Swarm Game Script Library | AI Steering Forces (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use steering_forces.gd alongside flock_separation.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name SteeringForces

static func seek(pos: Vector2, vel: Vector2, target: Vector2, max_speed: float) -> Vector2:
	var desired: Vector2 = (target - pos).normalized() * max_speed
	return desired - vel

static func flee(pos: Vector2, vel: Vector2, threat: Vector2, max_speed: float) -> Vector2:
	return seek(pos, vel, pos + (pos - threat), max_speed)

static func arrive(pos: Vector2, vel: Vector2, target: Vector2, max_speed: float, slow_radius: float = 80.0) -> Vector2:
	var offset: Vector2 = target - pos
	var dist: float = offset.length()
	if dist < 0.001:
		return -vel
	var speed: float = max_speed * minf(1.0, dist / maxf(slow_radius, 0.001))
	return (offset / dist) * speed - vel
