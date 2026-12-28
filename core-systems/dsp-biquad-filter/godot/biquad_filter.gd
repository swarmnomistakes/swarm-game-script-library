# Swarm Game Script Library | Biquad Filter Math (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure the filter with configure(mode, cutoff_hz, q, sample_rate), then pass PCM samples through process(x).
#   2. Zero external dependencies and zero network calls.

class_name BiquadFilter
extends RefCounted

var b0: float = 1.0
var b1: float = 0.0
var b2: float = 0.0
var a1: float = 0.0
var a2: float = 0.0
var z1: float = 0.0
var z2: float = 0.0

func configure(mode: String, cutoff_hz: float, q: float, sample_rate: float) -> void:
	var c: Dictionary = BiquadCoeffs.compute(mode, cutoff_hz, q, sample_rate)
	b0 = c["b0"]
	b1 = c["b1"]
	b2 = c["b2"]
	a1 = c["a1"]
	a2 = c["a2"]

func reset() -> void:
	z1 = 0.0
	z2 = 0.0

func process(x: float) -> float:
	var y: float = b0 * x + z1
	z1 = b1 * x - a1 * y + z2
	z2 = b2 * x - a2 * y
	return y
