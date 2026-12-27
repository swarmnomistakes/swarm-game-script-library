# Swarm Game Script Library | AI Steering Forces Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for steering_forces.gd.

extends RefCounted
class_name FlockSeparation

static func compute(agent_pos: Vector2, neighbors: Array[Vector2], min_dist: float = 36.0) -> Vector2:
	var push: Vector2 = Vector2.ZERO
	var count: int = 0
	for n in neighbors:
		var diff: Vector2 = agent_pos - n
		var d: float = diff.length()
		if d > 0.001 and d < min_dist:
			push += diff / (d * d)
			count += 1
	return push / float(count) if count > 0 else Vector2.ZERO
