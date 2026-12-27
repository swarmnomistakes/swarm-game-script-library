# Swarm Game Script Library | Multi-Stop Color Ramp Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for color_ramp.gd.

extends RefCounted
class_name ColorBlend

static func luminance(c: Color) -> float:
	return 0.2126 * c.r + 0.7152 * c.g + 0.0722 * c.b
