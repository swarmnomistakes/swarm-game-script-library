# Swarm Game Script Library | Multi-Stop Color Ramp (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use color_ramp.gd alongside color_blend.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name ColorRamp

static func sample(stops: Array[Dictionary], t: float) -> Color:
	if stops.is_empty():
		return Color.WHITE
	var x: float = clampf(t, 0.0, 1.0)
	if x <= float(stops[0]["pos"]):
		return stops[0]["color"]
	for i in range(stops.size() - 1):
		var a: Dictionary = stops[i]
		var b: Dictionary = stops[i + 1]
		var pa: float = float(a["pos"])
		var pb: float = float(b["pos"])
		if x >= pa and x <= pb:
			var u: float = (x - pa) / maxf(0.0001, pb - pa)
			return (a["color"] as Color).lerp(b["color"] as Color, u)
	return stops[stops.size() - 1]["color"]
