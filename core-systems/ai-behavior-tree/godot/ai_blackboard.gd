# Swarm Game Script Library | Behavior Tree Runner Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for behavior_tree_runner.gd.

extends RefCounted
class_name AiBlackboard

var _data: Dictionary = {}
var _types: Dictionary = {}

func declare_key(key: String, expected_type: int, default_value: Variant = null) -> void:
	_types[key] = expected_type
	if default_value != null:
		set_val(key, default_value)

func set_val(key: String, value: Variant) -> bool:
	if _types.has(key) and typeof(value) != int(_types[key]):
		push_error("AiBlackboard type mismatch for key: " + key)
		return false
	_data[key] = value
	return true

func get_val(key: String, fallback: Variant = null) -> Variant:
	return _data.get(key, fallback)

func has_key(key: String) -> bool:
	return _data.has(key)

func erase_key(key: String) -> void:
	_data.erase(key)
