# Swarm Game Script Library | Generic Object Pool (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use object_pool.gd alongside pool_ttl_tracker.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name ObjectPool

var _available: Array = []
var _factory: Callable

func setup(factory: Callable, prewarm: int = 0) -> void:
	_factory = factory
	for _i in range(maxi(0, prewarm)):
		_available.append(_factory.call())

func acquire() -> Variant:
	if not _available.is_empty():
		return _available.pop_back()
	return _factory.call() if _factory.is_valid() else null

func release(item: Variant) -> bool:
	if item == null:
		return false
	for existing in _available:
		if is_same(existing, item):
			return false
	_available.append(item)
	return true

func available_count() -> int:
	return _available.size()
