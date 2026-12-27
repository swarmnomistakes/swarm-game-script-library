# Swarm Game Script Library | Finite State Machine Base State (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Extend SwarmStateBase in child state scripts placed under SwarmStateMachine.
#   2. Override enter(), exit(), update(delta), and physics_update(delta).

class_name SwarmStateBase
extends Node

signal transition_requested(target_state: StringName, payload: Dictionary)

func enter(_payload: Dictionary = {}) -> void:
	pass

func exit() -> void:
	pass

func update(_delta: float) -> void:
	pass

func physics_update(_delta: float) -> void:
	pass

func request_transition(target_state: StringName, payload: Dictionary = {}) -> void:
	transition_requested.emit(target_state, payload)
