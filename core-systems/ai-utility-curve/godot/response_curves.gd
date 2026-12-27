# Swarm Game Script Library | Utility Curve Evaluator Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register actions with named considerations and response curves, then call select_best(context) to rank decisions.
#   2. Zero external dependencies and zero network calls.

class_name ResponseCurves
extends RefCounted

static func evaluate(x: float, kind: String = "linear", slope: float = 1.0, exponent: float = 2.0, midpoint: float = 0.5) -> float:
	var v: float = clampf(x, 0.0, 1.0)
	if kind == "quadratic":
		return clampf(pow(v, maxf(0.1, exponent)), 0.0, 1.0)
	if kind == "inverse":
		return 1.0 - v
	if kind == "logistic":
		return clampf(1.0 / (1.0 + exp(-(slope * 10.0) * (v - midpoint))), 0.0, 1.0)
	if kind == "step":
		return 1.0 if v >= midpoint else 0.0
	return clampf(v * slope, 0.0, 1.0)

static func compensate(score: float, count: int) -> float:
	if count <= 1 or score <= 0.0:
		return score
	var mod_factor: float = 1.0 - (1.0 / float(count))
	return score + ((1.0 - score) * mod_factor * score)
