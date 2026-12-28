# Swarm Game Script Library | Biquad Filter Math Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure the filter with configure(mode, cutoff_hz, q, sample_rate), then pass PCM samples through process(x).
#   2. Zero external dependencies and zero network calls.

class_name BiquadCoeffs
extends RefCounted

static func compute(mode: String, cutoff_hz: float, q: float, sample_rate: float) -> Dictionary:
	var sr: float = maxf(1.0, sample_rate)
	var fc: float = clampf(cutoff_hz, 10.0, sr * 0.45)
	var w0: float = TAU * fc / sr
	var cos_w: float = cos(w0)
	var alpha: float = sin(w0) / (2.0 * maxf(0.1, q))
	var b0: float = 0.0
	var b1: float = 0.0
	var b2: float = 0.0
	if mode == "highpass":
		b0 = (1.0 + cos_w) * 0.5
		b1 = -(1.0 + cos_w)
		b2 = (1.0 + cos_w) * 0.5
	elif mode == "bandpass":
		b0 = alpha
		b2 = -alpha
	elif mode == "notch":
		b0 = 1.0
		b1 = -2.0 * cos_w
		b2 = 1.0
	else:
		b0 = (1.0 - cos_w) * 0.5
		b1 = 1.0 - cos_w
		b2 = (1.0 - cos_w) * 0.5
	var inv: float = 1.0 / (1.0 + alpha)
	return {"b0": b0 * inv, "b1": b1 * inv, "b2": b2 * inv, "a1": (-2.0 * cos_w) * inv, "a2": (1.0 - alpha) * inv}
