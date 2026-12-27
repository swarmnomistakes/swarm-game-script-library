# Swarm Game Script Library | Analog Deadzone Curve (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure inner/outer deadzone and exponent, then pass raw (x, y) stick coordinates into process(x, y, dt).
#   2. Zero external dependencies and zero network calls.

class_name DeadzoneCurve
extends RefCounted

var inner: float = 0.15
var outer: float = 0.95
var exponent: float = 1.5
var digital_threshold: float = 0.65
var smoothing: float = 12.0
var value: Vector2 = Vector2.ZERO

func process(raw: Vector2, dt: float = 0.016) -> Dictionary:
	var dz: Vector2 = StickMath.apply_radial_deadzone(raw, inner, outer)
	var curved: Vector2 = StickMath.apply_exponent(dz, exponent)
	if smoothing > 0.0 and dt > 0.0:
		var alpha: float = minf(1.0, smoothing * dt)
		value = value.lerp(curved, alpha)
	else:
		value = curved
	return {"value": value, "left": value.x <= -digital_threshold, "right": value.x >= digital_threshold, "up": value.y >= digital_threshold, "down": value.y <= -digital_threshold}
