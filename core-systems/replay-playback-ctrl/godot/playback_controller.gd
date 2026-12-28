# Swarm Game Script Library | Replay Playback Controller (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use playback_controller.gd alongside timeline_bounds.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name PlaybackController

var total_frames: int = 0
var current_frame: int = 0
var speed: float = 1.0
var paused: bool = false
var _cursor: float = 0.0

func _init(frame_count: int) -> void:
	total_frames = max(0, frame_count)

func seek(frame: int) -> int:
	current_frame = TimelineBounds.clamp_frame(frame, total_frames)
	_cursor = float(current_frame)
	return current_frame

func step(dt: float, fps: float = 60.0) -> int:
	if paused or total_frames == 0:
		return current_frame
	_cursor = clampf(_cursor + dt * fps * speed, 0.0, float(total_frames - 1))
	current_frame = TimelineBounds.clamp_frame(int(floor(_cursor)), total_frames)
	return current_frame
