# Swarm Game Script Library | Delta State Compressor (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use delta_encoder.gd alongside delta_quantize.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name DeltaEncoder

const REMOVED_KEY: String = "__removed"

static func encode(prev_state: Dictionary, next_state: Dictionary, eps: float = 0.001) -> Dictionary:
	var diff: Dictionary = {}
	for k in next_state.keys():
		var nv: Variant = next_state[k]
		if not prev_state.has(k):
			diff[k] = nv
		elif (typeof(nv) == TYPE_FLOAT or typeof(nv) == TYPE_INT) and (typeof(prev_state[k]) == TYPE_FLOAT or typeof(prev_state[k]) == TYPE_INT):
			if absf(float(nv) - float(prev_state[k])) > eps:
				diff[k] = nv
		elif typeof(nv) != typeof(prev_state[k]):
			diff[k] = nv
		elif prev_state[k] != nv:
			diff[k] = nv
	var removed: Array = []
	for k in prev_state.keys():
		if not next_state.has(k):
			removed.append(k)
	if prev_state.has(REMOVED_KEY) or next_state.has(REMOVED_KEY):
		if diff.has(REMOVED_KEY) or not removed.is_empty():
			return {REMOVED_KEY: {"swarmDeltaEncoding": "escaped-v1", "changes": diff, "removed": removed}}
		return diff
	if not removed.is_empty():
		diff[REMOVED_KEY] = removed
	return diff

static func apply_delta(base_state: Dictionary, diff: Dictionary) -> Dictionary:
	var out: Dictionary = base_state.duplicate(true)
	var meta: Variant = diff.get(REMOVED_KEY, null)
	if typeof(meta) == TYPE_DICTIONARY and meta.size() == 3 and meta.get("swarmDeltaEncoding", "") == "escaped-v1" and meta.has("changes") and meta.has("removed"):
		for k in meta["changes"].keys():
			out[k] = meta["changes"][k]
		for rk in meta["removed"]:
			out.erase(rk)
		return out
	for k in diff.keys():
		if k == REMOVED_KEY and typeof(meta) == TYPE_ARRAY:
			continue
		out[k] = diff[k]
	if typeof(meta) == TYPE_ARRAY:
		for rk in meta:
			out.erase(rk)
	return out
