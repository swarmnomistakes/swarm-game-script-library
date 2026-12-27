# Swarm Game Script Library | Unified Input Action Router (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Add input_router.gd as an Autoload singleton or attach to a player Node.
#   2. Read get_move_vector() or call consume_buffered_action('ui_accept') in _physics_process.

class_name SwarmInputRouter
extends Node

signal input_device_changed(device_name: String)

@export var left_action: StringName = &"ui_left"
@export var right_action: StringName = &"ui_right"
@export var up_action: StringName = &"ui_up"
@export var down_action: StringName = &"ui_down"
@export var default_buffer_sec: float = 0.14
@export var deadzone: float = 0.15

var active_device: String = "keyboard"
var _buffered_actions: Dictionary = {}

func _input(event: InputEvent) -> void:
	var detected: String = active_device
	if event is InputEventKey or event is InputEventMouseButton:
		detected = "keyboard"
	elif event is InputEventJoypadButton or (event is InputEventJoypadMotion and absf(event.axis_value) > deadzone):
		detected = "gamepad"
	elif event is InputEventScreenTouch:
		detected = "touch"
	if detected != active_device:
		active_device = detected
		input_device_changed.emit(active_device)

func _process(delta: float) -> void:
	var expired: Array[StringName] = []
	for action_name in _buffered_actions.keys():
		var left: float = float(_buffered_actions[action_name]) - delta
		if left <= 0.0:
			expired.append(action_name)
		else:
			_buffered_actions[action_name] = left
	for action_name in expired:
		_buffered_actions.erase(action_name)

func get_move_vector() -> Vector2:
	return Input.get_vector(left_action, right_action, up_action, down_action, deadzone).limit_length(1.0)

func buffer_action(action_name: StringName, duration: float = -1.0) -> void:
	var ttl: float = default_buffer_sec if duration < 0.0 else duration
	_buffered_actions[action_name] = maxf(0.01, ttl)

func consume_buffered_action(action_name: StringName) -> bool:
	if _buffered_actions.has(action_name):
		_buffered_actions.erase(action_name)
		return true
	return false
