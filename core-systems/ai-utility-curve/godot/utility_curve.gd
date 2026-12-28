# Swarm Game Script Library | Utility Curve Evaluator (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register actions with register_action(name, considerations), then call select_best(context) to rank decisions. Curve evaluation uses evaluate(x, kind, slope, exponent, midpoint); the exponential curve is (exp(k * v) - 1) / (exp(k) - 1), with k equal to the greater of 0.01 and slope * 4 and v clamped to [0, 1]. Unknown curve names report an error and return NAN.
#   2. Zero external dependencies and zero network calls.

class_name UtilityCurve
extends RefCounted

var actions: Dictionary = {}

func register_action(name: String, considerations: Array) -> void:
	actions[name] = considerations

func score_action(name: String, context: Dictionary) -> float:
	if not actions.has(name):
		return 0.0
	var items: Array = actions[name]
	if items.is_empty():
		return 0.0
	var product: float = 1.0
	for cons in items:
		var raw: float = float(context.get(cons["key"], 0.0))
		var n: float = ResponseCurves.evaluate(raw, cons.get("kind", "linear"), float(cons.get("slope", 1.0)), float(cons.get("exponent", 2.0)), float(cons.get("midpoint", 0.5)))
		product *= n
		if product <= 0.0:
			return 0.0
	return ResponseCurves.compensate(product, items.size())

func select_best(context: Dictionary) -> Dictionary:
	var names: Array = actions.keys()
	names.sort()
	var best_name: String = ""
	var best_score: float = -1.0
	for action_name in names:
		var score: float = score_action(str(action_name), context)
		if score > best_score:
			best_score = score
			best_name = str(action_name)
	return {"action": best_name, "score": maxf(0.0, best_score)}
