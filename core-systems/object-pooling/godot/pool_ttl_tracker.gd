# Swarm Game Script Library | Generic Object Pool Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for object_pool.gd.

extends RefCounted
class_name PoolTtlTracker

var _items: Dictionary = {}
var _refs: Dictionary = {}

func track(item_id: int, ttl_sec: float, item_ref: Variant = null) -> void:
	_items[item_id] = ttl_sec
	if item_ref != null:
		_refs[item_id] = item_ref

func tick(delta: float, pool: ObjectPool = null) -> Array[int]:
	var expired: Array[int] = []
	for k in _items.keys().duplicate():
		_items[k] = float(_items[k]) - delta
		if float(_items[k]) <= 0.0:
			expired.append(int(k))
			if pool != null and _refs.has(k):
				pool.release(_refs[k])
			_items.erase(k)
			_refs.erase(k)
	return expired
