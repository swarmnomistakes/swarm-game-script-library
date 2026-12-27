# Swarm Game Script Library | Replay Input Logger (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use input_recorder.gd alongside input_rle.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name InputRecorder

var _frames: Array[int] = []

func record(mask: int) -> void:
	_frames.append(mask)

func export_rle() -> Array[Dictionary]:
	return InputRle.encode(_frames)

func clear() -> void:
	_frames.clear()
