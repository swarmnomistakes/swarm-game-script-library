# Swarm Game Script Library | Behavior Tree Runner Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for behavior_tree_runner.gd.

extends RefCounted
class_name AiBlackboard

var _data: Dictionary = {}

func set_val(key: String, value: Variant) -> void:
	_data[key] = value

func get_val(key: String, fallback: Variant = null) -> Variant:
	return _data.get(key, fallback)

func has_key(key: String) -> bool:
	return _data.has(key)

func erase_key(key: String) -> void:
	_data.erase(key)
