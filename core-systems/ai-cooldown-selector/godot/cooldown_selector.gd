# Swarm Game Script Library | Cooldown Weighted Selector (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Add choices with add_option(name, weight, cooldown, predicate), change them with set_weight(option_name, weight) and set_predicate(option_name, predicate), call tick(dt) each frame, and call pick() to choose an eligible action.
#   2. Zero external dependencies and zero network calls.

class_name CooldownSelector
extends RefCounted

var pool: WeightedPool = WeightedPool.new(2026)
var repeat_penalty: float = 0.5
var entries: Array[Dictionary] = []
var last_picked: String = ""

func add(option_name: String, weight: float = 1.0, cooldown: float = 0.0, predicate: Callable = Callable()) -> void:
	entries.append({"name": option_name, "weight": maxf(0.0, weight), "cooldown": maxf(0.0, cooldown), "timer": 0.0, "predicate": predicate})

func add_option(name: String, weight: float = 1.0, cooldown: float = 0.0, predicate: Callable = Callable()) -> void:
	add(name, weight, cooldown, predicate)

func set_weight(option_name: String, weight: float) -> bool:
	for e in entries:
		if e["name"] == option_name:
			e["weight"] = maxf(0.0, weight)
			return true
	return false

func set_predicate(option_name: String, predicate: Callable) -> bool:
	for e in entries:
		if e["name"] == option_name:
			e["predicate"] = predicate
			return true
	return false

func tick(dt: float) -> void:
	var d: float = maxf(0.0, dt)
	for e in entries:
		if float(e["timer"]) > 0.0:
			e["timer"] = maxf(0.0, float(e["timer"]) - d)

func pick() -> String:
	var weights: Array[float] = []
	for e in entries:
		var pred: Callable = e.get("predicate", Callable())
		var ok: bool = float(e["timer"]) <= 0.0 and float(e["weight"]) > 0.0 and ((not pred.is_valid()) or bool(pred.call()))
		weights.append(float(e["weight"]) * (repeat_penalty if e["name"] == last_picked else 1.0) if ok else 0.0)
	var idx: int = pool.pick_index(weights)
	if idx < 0:
		return ""
	entries[idx]["timer"] = entries[idx]["cooldown"]
	last_picked = str(entries[idx]["name"])
	return last_picked
