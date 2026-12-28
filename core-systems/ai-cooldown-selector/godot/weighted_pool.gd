# Swarm Game Script Library | Cooldown Weighted Selector Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Add choices with add_option(name, weight, cooldown, predicate), change them with set_weight(option_name, weight) and set_predicate(option_name, predicate), call tick(dt) each frame, and call pick() to choose an eligible action.
#   2. Zero external dependencies and zero network calls.

class_name WeightedPool
extends RefCounted

var _state: int = 2026

func _init(seed_value: int = 2026) -> void:
	_state = seed_value & 0xFFFFFFFF
	if _state == 0:
		_state = 1

func next_unit() -> float:
	_state = (1664525 * _state + 1013904223) & 0xFFFFFFFF
	return float(_state) / 4294967296.0

func pick_index(weights: Array[float]) -> int:
	var total: float = 0.0
	for w in weights:
		total += maxf(0.0, w)
	if total <= 0.0:
		return -1
	var target: float = next_unit() * total
	var acc: float = 0.0
	for i in range(weights.size()):
		acc += maxf(0.0, weights[i])
		if acc >= target and weights[i] > 0.0:
			return i
	return weights.size() - 1
