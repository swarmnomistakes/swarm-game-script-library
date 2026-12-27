# Swarm Game Script Library | Combat Damage and I-Frames Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for damage_calculator.gd.

extends RefCounted
class_name IframeTimer

var remaining: float = 0.0

func trigger(duration_sec: float = 0.5) -> void:
	remaining = maxf(remaining, duration_sec)

func tick(delta: float) -> void:
	remaining = maxf(0.0, remaining - delta)

func is_invulnerable() -> bool:
	return remaining > 0.0
