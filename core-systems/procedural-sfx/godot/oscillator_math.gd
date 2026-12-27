# Swarm Game Script Library | Procedural SFX Envelope and Osc Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for adsr_envelope.gd.

extends RefCounted
class_name OscillatorMath

static func sample_wave(kind: String, phase: float) -> float:
	var p: float = fposmod(phase, 1.0)
	match kind:
		"square":
			return 1.0 if p < 0.5 else -1.0
		"saw":
			return 2.0 * p - 1.0
		"triangle":
			return 4.0 * absf(p - 0.5) - 1.0
		_:
			return sin(p * TAU)
