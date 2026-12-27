# Swarm Game Script Library | Generic Object Pool Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for object_pool.gd.

extends RefCounted
class_name PoolTtlTracker

var _items: Dictionary = {}

func track(item_id: int, ttl_sec: float) -> void:
	_items[item_id] = ttl_sec

func tick(delta: float) -> Array[int]:
	var expired: Array[int] = []
	for k in _items.keys().duplicate():
		_items[k] = float(_items[k]) - delta
		if float(_items[k]) <= 0.0:
			expired.append(int(k))
			_items.erase(k)
	return expired
