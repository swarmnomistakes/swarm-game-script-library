# Swarm Game Script Library | Blackboard State Cache (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Write agent facts via set_value(key, value, ttl, scope), update counters via increment(key, amount, ttl, scope) and decrement(key, amount, ttl, scope), call tick(dt) to expire stale keys, and poll drain_dirty() for changes. Use snapshot_scopes() to read all named scopes separately. Combined snapshots keep unscoped values when a named scope has the same name.
#   2. Zero external dependencies and zero network calls.

class_name BlackboardCache
extends RefCounted

const DEFAULT_SCOPE: String = "global"
var _scopes: Dictionary = {"global": {}}
var _dirty: Dictionary = {}

func _dirty_id(key: String, scope: String) -> String:
	return key if scope == DEFAULT_SCOPE else scope + ":" + key

func set_value(key: String, value: Variant, ttl: float = -1.0, scope: String = DEFAULT_SCOPE) -> void:
	var s: String = scope if scope != "" else DEFAULT_SCOPE
	if not _scopes.has(s):
		_scopes[s] = {}
	var bucket: Dictionary = _scopes[s]
	var prev: BlackboardEntry = bucket.get(key, null)
	bucket[key] = BlackboardEntry.new(value, ttl)
	if prev == null or prev.value != value:
		_dirty[_dirty_id(key, s)] = true

func get_value(key: String, fallback: Variant = null, scope: String = DEFAULT_SCOPE) -> Variant:
	var s: String = scope if scope != "" else DEFAULT_SCOPE
	if not _scopes.has(s) or not _scopes[s].has(key):
		return fallback
	return (_scopes[s][key] as BlackboardEntry).value

func increment(key: String, amount: float = 1.0, ttl: float = -1.0, scope: String = DEFAULT_SCOPE) -> Variant:
	var s: String = scope if scope != "" else DEFAULT_SCOPE
	if not _scopes.has(s):
		_scopes[s] = {}
	var bucket: Dictionary = _scopes[s]
	var cur: float = 0.0
	var resolved_ttl: float = ttl
	if bucket.has(key):
		var v: Variant = (bucket[key] as BlackboardEntry).value
		if typeof(v) != TYPE_INT and typeof(v) != TYPE_FLOAT:
			push_error("Blackboard key is non-numeric: " + _dirty_id(key, s))
			return null
		cur = float(v)
		var previous: BlackboardEntry = bucket[key]
		if ttl < 0.0 and previous.has_ttl:
			resolved_ttl = previous.ttl
	var next_val: float = cur + amount
	bucket[key] = BlackboardEntry.new(next_val, resolved_ttl)
	_dirty[_dirty_id(key, s)] = true
	return next_val

func decrement(key: String, amount: float = 1.0, ttl: float = -1.0, scope: String = DEFAULT_SCOPE) -> Variant:
	return increment(key, -amount, ttl, scope)

func tick(dt: float) -> Array[String]:
	var expired: Array[String] = []
	for s in _scopes.keys():
		var bucket: Dictionary = _scopes[s]
		for k in bucket.keys().duplicate():
			if (bucket[k] as BlackboardEntry).tick(dt):
				bucket.erase(k)
				var did: String = _dirty_id(str(k), str(s))
				_dirty[did] = true
				expired.append(did)
	return expired

func drain_dirty() -> Array[String]:
	var out: Array[String] = []
	for k in _dirty.keys():
		out.append(str(k))
	out.sort()
	_dirty.clear()
	return out

func snapshot(scope: String = "") -> Dictionary:
	var out: Dictionary = {}
	if scope != "":
		for k in _scopes.get(scope, {}).keys():
			out[k] = (_scopes[scope][k] as BlackboardEntry).value
		return out
	for k in _scopes[DEFAULT_SCOPE].keys():
		out[k] = (_scopes[DEFAULT_SCOPE][k] as BlackboardEntry).value
	for s in _scopes.keys():
		if s != DEFAULT_SCOPE and not (_scopes[s] as Dictionary).is_empty():
			var sub: Dictionary = {}
			for k in _scopes[s].keys():
				sub[k] = (_scopes[s][k] as BlackboardEntry).value
			if not out.has(s):
				out[s] = sub
	return out

func snapshot_scopes() -> Dictionary:
	var result: Dictionary = {}
	for s in _scopes.keys():
		if s != DEFAULT_SCOPE and not (_scopes[s] as Dictionary).is_empty():
			var sub: Dictionary = {}
			for k in _scopes[s].keys():
				sub[k] = (_scopes[s][k] as BlackboardEntry).value
			result[s] = sub
	return result
