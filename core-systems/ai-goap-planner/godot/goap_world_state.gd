# Swarm Game Script Library | GOAP Mini Planner Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Define actions with preconditions, effects, and cost, then call plan(start_state, goal_state) to retrieve an ordered plan.
#   2. Zero external dependencies and zero network calls.

class_name GoapWorldState
extends RefCounted

static func matches(state: Dictionary, req: Dictionary) -> bool:
	for k in req.keys():
		if state.get(k) != req[k]:
			return false
	return true

static func apply_effects(state: Dictionary, effects: Dictionary) -> Dictionary:
	var nxt: Dictionary = state.duplicate()
	for k in effects.keys():
		nxt[k] = effects[k]
	return nxt

static func mismatch_count(state: Dictionary, goal: Dictionary) -> int:
	var count: int = 0
	for k in goal.keys():
		if state.get(k) != goal[k]:
			count += 1
	return count
