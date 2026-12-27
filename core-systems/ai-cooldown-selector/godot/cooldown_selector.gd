# Swarm Game Script Library | Cooldown Weighted Selector (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Add choices with weight and cooldown duration, tick(dt) each frame, and call pick() to choose an eligible action.
#   2. Zero external dependencies and zero network calls.

class_name CooldownSelector
extends RefCounted

var pool: WeightedPool = WeightedPool.new(2026)
var repeat_penalty: float = 0.5
var entries: Array[Dictionary] = []
var last_picked: String = ""

func add_option(name: String, weight: float = 1.0, cooldown: float = 0.0) -> void:
	entries.append({"name": name, "weight": maxf(0.0, weight), "cooldown": maxf(0.0, cooldown), "timer": 0.0})

func tick(dt: float) -> void:
	for e in entries:
		e["timer"] = maxf(0.0, float(e["timer"]) - maxf(0.0, dt))

func pick() -> String:
	var weights: Array[float] = []
	for e in entries:
		if float(e["timer"]) > 0.0:
			weights.append(0.0)
		else:
			var w: float = float(e["weight"])
			if e["name"] == last_picked:
				w *= repeat_penalty
			weights.append(w)
	var idx: int = pool.pick_index(weights)
	if idx < 0:
		return ""
	entries[idx]["timer"] = entries[idx]["cooldown"]
	last_picked = str(entries[idx]["name"])
	return last_picked
