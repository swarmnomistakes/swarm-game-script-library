# Swarm Game Script Library | Utility Curve Evaluator (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register actions with named considerations and response curves, then call select_best(context) to rank decisions.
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
