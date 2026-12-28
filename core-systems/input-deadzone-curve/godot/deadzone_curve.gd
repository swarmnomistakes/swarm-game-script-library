# Swarm Game Script Library | Analog Deadzone Curve (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure inner/outer deadzone, exponent, and radial or axial mode, then pass raw stick coordinates into process(raw). The same method also accepts separate x and y coordinates followed by an optional time step.
#   2. Zero external dependencies and zero network calls.

class_name DeadzoneCurve
extends RefCounted

var inner: float = 0.15
var outer: float = 0.95
var exponent: float = 1.5
var digital_threshold: float = 0.65
var smoothing: float = 12.0
var mode: String = "radial"
var value: Vector2 = Vector2.ZERO

# Accepts the original Vector2 form process(raw, dt), or separate x and y coordinates.
func process(raw: Variant, raw_y: float = 0.016, dt: float = 0.016) -> Dictionary:
	var input: Vector2
	var delta: float = dt
	if raw is Vector2 or raw is Vector2i:
		input = Vector2(raw)
		delta = raw_y
	else:
		input = Vector2(float(raw), raw_y)
	var target: Vector2
	if mode == "axial":
		var dz: Vector2 = StickMath.apply_axial_deadzone(input, inner, outer)
		target = Vector2(0.0 if dz.x == 0.0 else signf(dz.x) * pow(absf(dz.x), exponent), 0.0 if dz.y == 0.0 else signf(dz.y) * pow(absf(dz.y), exponent))
	else:
		target = StickMath.apply_exponent(StickMath.apply_radial_deadzone(input, inner, outer), exponent)
	if smoothing > 0.0 and delta > 0.0:
		var alpha: float = minf(1.0, smoothing * delta)
		value = value.lerp(target, alpha)
	else:
		value = target
	return {"value": value, "left": value.x <= -digital_threshold, "right": value.x >= digital_threshold, "up": value.y >= digital_threshold, "down": value.y <= -digital_threshold, "x": value.x, "y": value.y, "magnitude": value.length(), "digital": value.length() >= digital_threshold}
