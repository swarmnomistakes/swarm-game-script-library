# Swarm Game Script Library | Fixed Tick Network Clock Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for tick_clock.gd.

extends RefCounted
class_name TickSmoother

var offset: float = 0.0

func update_offset(measured_error: float, gain: float = 0.1) -> float:
	offset += (measured_error - offset) * clampf(gain, 0.0, 1.0)
	return offset
