# Swarm Game Script Library | Node Finite State Machine (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach state_machine.gd to a Node and add SwarmStateBase child nodes.
#   2. Set initial_state in the Inspector or call transition_to(&'Idle').

class_name SwarmStateMachine
extends Node

signal state_changed(previous_state: StringName, current_state: StringName)

@export var initial_state: StringName = &""

var current_state: Node = null
var current_state_name: StringName = &""
var _states: Dictionary = {}

func _ready() -> void:
	for child in get_children():
		if child.has_method("enter") and child.has_method("exit"):
			var key: StringName = StringName(child.name)
			_states[key] = child
			if child.has_signal("transition_requested"):
				child.connect("transition_requested", Callable(self, "transition_to"))
	if not initial_state.is_empty() and _states.has(initial_state):
		transition_to(initial_state)
	elif not _states.is_empty():
		transition_to(_states.keys()[0])

func _process(delta: float) -> void:
	if current_state != null and current_state.has_method("update"):
		current_state.call("update", delta)

func _physics_process(delta: float) -> void:
	if current_state != null and current_state.has_method("physics_update"):
		current_state.call("physics_update", delta)

func transition_to(target_state: StringName, payload: Dictionary = {}) -> bool:
	if not _states.has(target_state):
		return false
	var prev_name: StringName = current_state_name
	if current_state != null and current_state.has_method("exit"):
		current_state.call("exit")
	current_state = _states[target_state]
	current_state_name = target_state
	if current_state.has_method("enter"):
		current_state.call("enter", payload)
	state_changed.emit(prev_name, current_state_name)
	return true
