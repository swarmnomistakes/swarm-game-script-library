# Swarm Game Script Library | Delta State Compressor (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use delta_encoder.gd alongside delta_quantize.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name DeltaEncoder

static func encode(prev_state: Dictionary, next_state: Dictionary, eps: float = 0.001) -> Dictionary:
	var diff: Dictionary = {}
	for k in next_state.keys():
		var nv: Variant = next_state[k]
		if not prev_state.has(k):
			diff[k] = nv
		elif typeof(nv) == TYPE_FLOAT or typeof(nv) == TYPE_INT:
			if absf(float(nv) - float(prev_state[k])) > eps:
				diff[k] = nv
		elif prev_state[k] != nv:
			diff[k] = nv
	return diff

static func apply_delta(base_state: Dictionary, diff: Dictionary) -> Dictionary:
	var out: Dictionary = base_state.duplicate(true)
	for k in diff.keys():
		out[k] = diff[k]
	return out
