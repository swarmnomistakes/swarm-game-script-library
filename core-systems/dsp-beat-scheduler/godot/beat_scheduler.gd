# Swarm Game Script Library | Beat Grid Scheduler (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register step events by tick offset and call poll(current_time, lookahead) each frame or audio block.
#   2. Zero external dependencies and zero network calls.

class_name BeatScheduler
extends RefCounted

var grid: TempoGrid = TempoGrid.new()
var _events: Array[Dictionary] = []

func schedule(tick: int, label: String) -> void:
	var t: int = max(0, tick)
	_events.append({"tick": t, "time": grid.tick_to_seconds(t), "label": label, "fired": false})

func poll(current_time: float, lookahead: float = 0.05) -> Array[Dictionary]:
	var end_time: float = current_time + maxf(0.0, lookahead)
	var due: Array[Dictionary] = []
	for ev in _events:
		if not ev["fired"] and ev["time"] <= end_time:
			ev["fired"] = true
			due.append(ev)
	return due

func reset() -> void:
	for ev in _events:
		ev["fired"] = false
