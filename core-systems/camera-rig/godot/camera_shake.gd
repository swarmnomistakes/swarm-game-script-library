# Swarm Game Script Library | Camera Follow and Shake Rig Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for camera_follow.gd.

extends RefCounted
class_name CameraShake

var trauma: float = 0.0
var decay: float = 1.6
var max_offset: float = 12.0

func add_trauma(amount: float) -> void:
	trauma = clampf(trauma + amount, 0.0, 1.0)

func tick(delta: float) -> Vector2:
	trauma = maxf(0.0, trauma - decay * delta)
	var power: float = trauma * trauma
	return Vector2(randf_range(-1.0, 1.0), randf_range(-1.0, 1.0)) * max_offset * power
