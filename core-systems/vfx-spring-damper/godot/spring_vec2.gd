# Swarm Game Script Library | Critical Spring Damper Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for spring_damper.gd.

extends RefCounted
class_name SpringVec2

static func settle_check(pos: Vector2, target: Vector2, eps: float = 0.001) -> bool:
	return pos.distance_to(target) <= eps
