# Swarm Game Script Library | ADSR Envelope Generator Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Call trigger() on note-on, gate_off() on note-off, and step() once per audio sample to obtain gain in [0, 1].
#   2. Zero external dependencies and zero network calls.

class_name AdsrCurve
extends RefCounted

static func time_to_coeff(seconds: float, sample_rate: float, target_ratio: float = 0.0001) -> float:
	var samples: float = maxf(1.0, seconds * sample_rate)
	return exp(-log((1.0 + target_ratio) / target_ratio) / samples)

static func db_to_linear(db: float) -> float:
	return pow(10.0, db / 20.0)
