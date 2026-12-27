# Swarm Game Script Library | Directional Charge Detector Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Pass normalized stick or d-pad axes into update(x, y, dt) and check consume_charge_release(direction) for specials.
#   2. Zero external dependencies and zero network calls.

class_name DirectionQuantizer
extends RefCounted

static func to_cardinal(x: float, y: float, threshold: float = 0.35) -> String:
	if absf(x) < threshold and absf(y) < threshold:
		return "neutral"
	if absf(x) >= absf(y):
		return "right" if x > 0.0 else "left"
	return "up" if y > 0.0 else "down"
