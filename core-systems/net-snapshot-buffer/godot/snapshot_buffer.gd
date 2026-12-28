# Swarm Game Script Library | Network Snapshot Buffer (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use snapshot_buffer.gd alongside snapshot_lerp.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name SnapshotBuffer

var capacity: int = 32
var _items: Array[Dictionary] = []

func _init(max_items: int = 32) -> void:
	capacity = max(2, max_items)

func push(tick_time: float, pos: Vector2) -> void:
	var inserted: bool = false
	for i in range(_items.size()):
		var t: float = float(_items[i]["t"])
		if t == tick_time:
			_items[i] = {"t": tick_time, "pos": pos}
			inserted = true
			break
		elif tick_time < t:
			_items.insert(i, {"t": tick_time, "pos": pos})
			inserted = true
			break
	if not inserted:
		_items.append({"t": tick_time, "pos": pos})
	while _items.size() > capacity:
		_items.pop_front()

func sample(render_time: float) -> Vector2:
	return SnapshotLerp.sample_items(_items, render_time)
