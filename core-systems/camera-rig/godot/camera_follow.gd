# Swarm Game Script Library | Camera Follow and Shake Rig (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use camera_follow.gd alongside camera_shake.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name CameraFollow

static func step(current: Vector2, target: Vector2, delta: float, smooth_speed: float = 8.0) -> Vector2:
	var t: float = 1.0 - exp(-maxf(0.01, smooth_speed) * delta)
	return current.lerp(target, t)
