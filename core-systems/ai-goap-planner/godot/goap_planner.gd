# Swarm Game Script Library | GOAP Mini Planner (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Define actions with preconditions, effects, and cost, then call plan(start_state, goal_state) to retrieve an ordered plan.
#   2. Zero external dependencies and zero network calls.

class_name GoapPlanner
extends RefCounted

var actions: Array[Dictionary] = []
var max_nodes: int = 256

func add_action(name: String, cost: float, preconditions: Dictionary, effects: Dictionary) -> void:
	actions.append({"name": name, "cost": maxf(0.01, cost), "preconditions": preconditions, "effects": effects})

func plan(start_state: Dictionary, goal_state: Dictionary) -> Array[String]:
	var open: Array[Dictionary] = [{"f": float(GoapWorldState.mismatch_count(start_state, goal_state)), "g": 0.0, "state": start_state.duplicate(), "path": []}]
	var visited: int = 0
	while not open.is_empty() and visited < max_nodes:
		open.sort_custom(func(a, b): return a["f"] < b["f"])
		var cur: Dictionary = open.pop_front()
		visited += 1
		if GoapWorldState.matches(cur["state"], goal_state):
			var out: Array[String] = []
			for step_name in cur["path"]:
				out.append(str(step_name))
			return out
		for act in actions:
			if not GoapWorldState.matches(cur["state"], act["preconditions"]):
				continue
			var nxt: Dictionary = GoapWorldState.apply_effects(cur["state"], act["effects"])
			var ng: float = float(cur["g"]) + float(act["cost"])
			var next_path: Array = cur["path"].duplicate()
			next_path.append(act["name"])
			open.append({"f": ng + float(GoapWorldState.mismatch_count(nxt, goal_state)), "g": ng, "state": nxt, "path": next_path})
	return []
