# Swarm Game Script Library | Blackboard State Cache (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Write agent facts via set_value(key, value, ttl), call tick(dt) to expire stale keys, and poll drain_dirty() for changes.
#   2. Zero external dependencies and zero network calls.

class_name BlackboardCache
extends RefCounted

var _entries: Dictionary = {}
var _dirty: Dictionary = {}

func set_value(key: String, value: Variant, ttl: float = -1.0) -> void:
	var prev: Variant = _entries[key].value if _entries.has(key) else null
	_entries[key] = BlackboardEntry.new(value, ttl)
	if prev != value or not _dirty.has(key):
		_dirty[key] = true

func get_value(key: String, fallback: Variant = null) -> Variant:
	if not _entries.has(key):
		return fallback
	return _entries[key].value

func tick(dt: float) -> Array[String]:
	var expired: Array[String] = []
	for k in _entries.keys():
		if _entries[k].tick(dt):
			expired.append(str(k))
	for k in expired:
		_entries.erase(k)
		_dirty[k] = true
	return expired

func drain_dirty() -> Array[String]:
	var out: Array[String] = []
	for k in _dirty.keys():
		out.append(str(k))
	_dirty.clear()
	return out
