# Swarm Game Script Library | Network Snapshot Buffer Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for snapshot_buffer.gd.

extends RefCounted
class_name SnapshotLerp

static func sample_items(items: Array[Dictionary], render_time: float) -> Vector2:
	if items.is_empty():
		return Vector2.ZERO
	if render_time <= float(items[0]["t"]):
		return items[0]["pos"]
	if render_time >= float(items[items.size() - 1]["t"]):
		return items[items.size() - 1]["pos"]
	for i in range(items.size() - 1):
		var a: Dictionary = items[i]
		var b: Dictionary = items[i + 1]
		var ta: float = float(a["t"])
		var tb: float = float(b["t"])
		if render_time >= ta and render_time <= tb:
			var span: float = tb - ta
			if span == 0.0:
				return b["pos"]
			var alpha: float = (render_time - ta) / span
			return (a["pos"] as Vector2).lerp(b["pos"] as Vector2, alpha)
	return items[items.size() - 1]["pos"]
