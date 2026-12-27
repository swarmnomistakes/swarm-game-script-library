# Swarm Game Script Library | Status Effect Stacker (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use status_effect_tracker.gd alongside effect_definition.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name StatusEffectTracker

var _active: Dictionary = {}

func apply(effect_id: String, duration: float, stacks: int = 1, max_stacks: int = 5) -> void:
	if not _active.has(effect_id):
		_active[effect_id] = {"time": duration, "stacks": mini(stacks, max_stacks)}
	else:
		var e: Dictionary = _active[effect_id]
		e["time"] = maxf(float(e["time"]), duration)
		e["stacks"] = mini(int(e["stacks"]) + stacks, max_stacks)

func tick(delta: float) -> void:
	for k in _active.keys().duplicate():
		_active[k]["time"] = float(_active[k]["time"]) - delta
		if float(_active[k]["time"]) <= 0.0:
			_active.erase(k)

func get_stacks(effect_id: String) -> int:
	return int(_active[effect_id]["stacks"]) if _active.has(effect_id) else 0
