# Swarm Game Script Library | Analog Deadzone Curve Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure inner/outer deadzone and exponent, then pass raw (x, y) stick coordinates into process(x, y, dt).
#   2. Zero external dependencies and zero network calls.

class_name StickMath
extends RefCounted

static func apply_radial_deadzone(raw: Vector2, inner: float = 0.15, outer: float = 0.95) -> Vector2:
	var mag: float = raw.length()
	if mag <= inner or mag <= 0.000001:
		return Vector2.ZERO
	var norm: float = clampf((mag - inner) / maxf(0.000001, outer - inner), 0.0, 1.0)
	return (raw / mag) * norm

static func apply_exponent(vec: Vector2, exponent: float = 1.5) -> Vector2:
	var mag: float = vec.length()
	if mag <= 0.000001:
		return Vector2.ZERO
	return (vec / mag) * pow(minf(1.0, mag), maxf(0.1, exponent))
