# Swarm Game Script Library | Easing Curve Library (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use easing_curves.gd alongside bounce_curves.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name EasingCurves

static func ease_in_out_cubic(t: float) -> float:
	var x: float = clampf(t, 0.0, 1.0)
	return 4.0 * x * x * x if x < 0.5 else 1.0 - pow(-2.0 * x + 2.0, 3.0) * 0.5

static func ease_out_back(t: float) -> float:
	var x: float = clampf(t, 0.0, 1.0)
	const C1: float = 1.70158
	const C3: float = C1 + 1.0
	return 1.0 + C3 * pow(x - 1.0, 3.0) + C1 * pow(x - 1.0, 2.0)

static func ease_in_out_quint(t: float) -> float:
	var x: float = clampf(t, 0.0, 1.0)
	return 16.0 * pow(x, 5.0) if x < 0.5 else 1.0 - pow(-2.0 * x + 2.0, 5.0) * 0.5

static func ease_out_elastic(t: float) -> float:
	var x: float = clampf(t, 0.0, 1.0)
	if x == 0.0 or x == 1.0:
		return x
	const C4: float = (2.0 * PI) / 3.0
	return pow(2.0, -10.0 * x) * sin((x * 10.0 - 0.75) * C4) + 1.0
