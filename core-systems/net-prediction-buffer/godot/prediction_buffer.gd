# Swarm Game Script Library | Client Prediction Ring Buffer (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use prediction_buffer.gd alongside reconcile_helper.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name PredictionBuffer

var _entries: Dictionary = {}
var max_history: int = 120

func _init(history_limit: int = 120) -> void:
	max_history = max(8, history_limit)

func record(tick: int, input_data: Variant, state_data: Variant) -> void:
	_entries[tick] = {"input": input_data, "state": state_data}
	var cutoff: int = tick - max_history
	for k in _entries.keys():
		if int(k) < cutoff:
			_entries.erase(k)

func get_entry(tick: int) -> Dictionary:
	return _entries.get(tick, {})

func pending_inputs_after(ack_tick: int) -> Array:
	var ticks: Array = _entries.keys().filter(func(t): return int(t) > ack_tick)
	ticks.sort()
	var out: Array = []
	for t in ticks:
		out.append({"tick": t, "input": _entries[t]["input"]})
	return out
