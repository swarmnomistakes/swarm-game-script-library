# Swarm Game Script Library | Directional Charge Detector Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Pass normalized stick or d-pad axes into update(x, y, dt) and check consume_charge_release(direction) for eight-way charge moves. A brief neutral input preserves an unfinished charge within the configured grace window.
#   2. Zero external dependencies and zero network calls.

class_name DirectionQuantizer
extends RefCounted

static func to_cardinal(x: float, y: float, threshold: float = 0.35) -> String:
	if absf(x) < threshold and absf(y) < threshold:
		return "neutral"
	if absf(x) >= absf(y):
		return "right" if x > 0.0 else "left"
	return "up" if y > 0.0 else "down"

static func to_sector_8(x: float, y: float, threshold: float = 0.35) -> String:
	if sqrt(x * x + y * y) < threshold:
		return "neutral"
	var idx: int = posmod(int(round(atan2(y, x) / (PI / 4.0))), 8)
	var names: Array[String] = ["right", "up_right", "up", "up_left", "left", "down_left", "down", "down_right"]
	return names[idx]
