# Swarm Game Script Library | Critical Spring Damper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use spring_damper.gd alongside spring_vec2.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name SpringDamper

static func step(current: float, target: float, velocity: float, smooth_time: float, dt: float) -> Vector2:
	var st: float = maxf(0.0001, smooth_time)
	var omega: float = 2.0 / st
	var x: float = omega * dt
	var exp_term: float = 1.0 / (1.0 + x + 0.48 * x * x + 0.235 * x * x * x)
	var change: float = current - target
	var temp: float = (velocity + omega * change) * dt
	var new_vel: float = (velocity - omega * temp) * exp_term
	var new_val: float = target + (change + temp) * exp_term
	return Vector2(new_val, new_vel)
