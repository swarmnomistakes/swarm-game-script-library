# Swarm Game Script Library | Easing Curve Library Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for easing_curves.gd.

extends RefCounted
class_name BounceCurves

static func ease_out_bounce(t: float) -> float:
	var x: float = clampf(t, 0.0, 1.0)
	const N1: float = 7.5625
	const D1: float = 2.75
	if x < 1.0 / D1:
		return N1 * x * x
	if x < 2.0 / D1:
		x -= 1.5 / D1
		return N1 * x * x + 0.75
	if x < 2.5 / D1:
		x -= 2.25 / D1
		return N1 * x * x + 0.9375
	x -= 2.625 / D1
	return N1 * x * x + 0.984375
