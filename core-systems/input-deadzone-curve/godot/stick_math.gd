# Swarm Game Script Library | Analog Deadzone Curve Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure inner/outer deadzone, exponent, and radial or axial mode, then pass raw stick coordinates into process(raw). The same method also accepts separate x and y coordinates followed by an optional time step.
#   2. Zero external dependencies and zero network calls.

class_name StickMath
extends RefCounted

static func apply_radial_deadzone(raw: Vector2, inner: float = 0.15, outer: float = 0.95) -> Vector2:
	var mag: float = raw.length()
	if mag <= inner or mag <= 1e-6:
		return Vector2.ZERO
	var norm: float = minf(1.0, (mag - inner) / maxf(1e-6, outer - inner))
	return (raw / mag) * norm

static func apply_axial_deadzone(raw: Vector2, inner: float = 0.15, outer: float = 0.95) -> Vector2:
	var span: float = maxf(1e-6, outer - inner)
	var ax: float = 0.0 if absf(raw.x) <= inner else signf(raw.x) * minf(1.0, (absf(raw.x) - inner) / span)
	var ay: float = 0.0 if absf(raw.y) <= inner else signf(raw.y) * minf(1.0, (absf(raw.y) - inner) / span)
	return Vector2(ax, ay)

static func apply_exponent(vec: Vector2, exponent: float = 1.5) -> Vector2:
	var mag: float = vec.length()
	if mag <= 1e-6:
		return Vector2.ZERO
	return (vec / mag) * pow(minf(1.0, mag), maxf(0.1, exponent))
