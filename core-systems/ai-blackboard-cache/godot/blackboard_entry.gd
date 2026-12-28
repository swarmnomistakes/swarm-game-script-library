# Swarm Game Script Library | Blackboard State Cache Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Write agent facts via set_value(key, value, ttl, scope), update counters via increment(key, amount, ttl, scope) and decrement(key, amount, ttl, scope), call tick(dt) to expire stale keys, and poll drain_dirty() for changes. Use snapshot_scopes() to read all named scopes separately. Combined snapshots keep unscoped values when a named scope has the same name.
#   2. Zero external dependencies and zero network calls.

class_name BlackboardEntry
extends RefCounted

var value: Variant = null
var has_ttl: bool = false
var ttl: float = 0.0

func _init(p_value: Variant, p_ttl: float = -1.0) -> void:
	value = p_value
	if p_ttl >= 0.0:
		has_ttl = true
		ttl = p_ttl

func tick(dt: float) -> bool:
	if not has_ttl:
		return false
	ttl -= maxf(0.0, dt)
	return ttl <= 0.0
