# Swarm Game Script Library | AI Vision Cone and Threat Memory (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use vision_cone.gd alongside threat_memory.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name VisionCone

static func can_see(origin: Vector2, forward: Vector2, target: Vector2, view_range: float = 220.0, half_angle_deg: float = 45.0) -> bool:
	var diff: Vector2 = target - origin
	var dist: float = diff.length()
	if dist > view_range or dist < 0.001:
		return dist < 0.001
	var cos_theta: float = forward.normalized().dot(diff / dist)
	return cos_theta >= cos(deg_to_rad(half_angle_deg))
