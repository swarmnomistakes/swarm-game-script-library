# Swarm Game Script Library | Beat Grid Scheduler (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register step events with schedule(tick, label) and call poll(current_time, lookahead) each frame or audio block. Swing continuously remaps time within each beat while preserving whole-beat times.
#   2. Zero external dependencies and zero network calls.

class_name BeatScheduler
extends RefCounted

var grid: TempoGrid = TempoGrid.new()
var _events: Array[Dictionary] = []

func schedule(tick: int, label: String) -> void:
	var t: int = max(0, tick)
	var time: float = grid.tick_to_seconds(t)
	var event: Dictionary = {"tick": t, "time": time, "label": label, "fired": false}
	var at: int = _events.size()
	while at > 0 and float(_events[at - 1]["time"]) > time:
		at -= 1
	_events.insert(at, event)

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
