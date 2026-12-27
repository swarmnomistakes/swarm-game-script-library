# Swarm Game Script Library | Replay Playback Controller Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for playback_controller.gd.

extends RefCounted
class_name TimelineBounds

static func clamp_frame(frame: int, total: int) -> int:
	if total <= 0:
		return 0
	return clampi(frame, 0, total - 1)
