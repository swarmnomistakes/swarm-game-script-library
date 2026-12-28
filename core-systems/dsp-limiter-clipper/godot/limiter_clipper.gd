# Swarm Game Script Library | Limiter and Soft Clipper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure the ceiling and attack/release times, select tanh or cubic clipping, then pass each mono sample through process(sample).
#   2. Zero external dependencies and zero network calls.

class_name LimiterClipper
extends RefCounted

var ceiling: float = 0.89125
var attack_coeff: float = 0.9
var release_coeff: float = 0.999
var drive: float = 1.0
var soft_clip: bool = true
var clip_mode: String = "tanh"
var envelope: float = 0.0

func configure(sample_rate: float, ceiling_db: float, attack_ms: float, release_ms: float) -> void:
	ceiling = GainMath.db_to_linear(ceiling_db)
	attack_coeff = exp(-1.0 / maxf(1.0, sample_rate * (attack_ms / 1000.0)))
	release_coeff = exp(-1.0 / maxf(1.0, sample_rate * (release_ms / 1000.0)))

func process(sample: float) -> float:
	var x: float = sample * drive
	if soft_clip:
		x = GainMath.soft_clip_cubic(x, 1.0) if clip_mode == "cubic" else GainMath.soft_clip_tanh(x, 1.0)
	var mag: float = absf(x)
	var c: float = attack_coeff if mag > envelope else release_coeff
	envelope = c * envelope + (1.0 - c) * mag
	var gain: float = 1.0 if envelope <= ceiling else (ceiling / maxf(0.000001, envelope))
	return clampf(x * gain, -ceiling, ceiling)
