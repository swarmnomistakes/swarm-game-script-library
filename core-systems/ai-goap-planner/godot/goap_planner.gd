# Swarm Game Script Library | GOAP Mini Planner (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Define actions with add_action(name, cost, preconditions, effects), then call plan(start_state, goal_state) to retrieve the lowest-cost plan or plan_with_status(start_state, goal_state) to also read the planning status.
#   2. Zero external dependencies and zero network calls.

class_name GoapPlanner
extends RefCounted

const STATUS_OK: String = "ok"
const STATUS_ALREADY_SATISFIED: String = "already_satisfied"
const STATUS_NO_PLAN: String = "no_plan"
const STATUS_NODE_LIMIT: String = "node_limit"

var actions: Array[Dictionary] = []
var max_nodes: int = 256
var last_status: String = STATUS_NO_PLAN

func add_action(name: String, cost: float, preconditions: Dictionary, effects: Dictionary) -> void:
	actions.append({
		"name": name,
		"cost": maxf(0.01, cost),
		"preconditions": preconditions.duplicate(true),
		"effects": effects.duplicate(true)
	})

func plan_with_status(start_state: Dictionary, goal_state: Dictionary) -> Dictionary:
	if GoapWorldState.matches(start_state, goal_state):
		last_status = STATUS_ALREADY_SATISFIED
		return {"status": STATUS_ALREADY_SATISFIED, "plan": [], "cost": 0.0}
	var open: Array[Dictionary] = [{"g": 0.0, "order": 0, "state": start_state.duplicate(true), "path": []}]
	var best_cost: Dictionary = {GoapWorldState.key(start_state): 0.0}
	var counter: int = 0
	var expanded: int = 0
	while not open.is_empty():
		var best_idx: int = 0
		for i in range(1, open.size()):
			if float(open[i]["g"]) < float(open[best_idx]["g"]) or (float(open[i]["g"]) == float(open[best_idx]["g"]) and int(open[i]["order"]) < int(open[best_idx]["order"])):
				best_idx = i
		var cur: Dictionary = open[best_idx]
		open.remove_at(best_idx)
		var skey: String = GoapWorldState.key(cur["state"])
		if float(cur["g"]) > float(best_cost.get(skey, INF)) + 1e-9:
			continue
		if GoapWorldState.matches(cur["state"], goal_state):
			last_status = STATUS_OK
			return {"status": STATUS_OK, "plan": cur["path"], "cost": float(cur["g"])}
		expanded += 1
		if expanded > max_nodes:
			last_status = STATUS_NODE_LIMIT
			return {"status": STATUS_NODE_LIMIT, "plan": [], "cost": 0.0}
		for act in actions:
			if not GoapWorldState.matches(cur["state"], act["preconditions"]):
				continue
			var nxt: Dictionary = GoapWorldState.apply_effects(cur["state"], act["effects"])
			var nkey: String = GoapWorldState.key(nxt)
			var ng: float = float(cur["g"]) + float(act["cost"])
			if (not best_cost.has(nkey)) or ng + 1e-9 < float(best_cost[nkey]):
				best_cost[nkey] = ng
				counter += 1
				var next_path: Array = (cur["path"] as Array).duplicate()
				next_path.append(act["name"])
				open.append({"g": ng, "order": counter, "state": nxt, "path": next_path})
	last_status = STATUS_NO_PLAN
	return {"status": STATUS_NO_PLAN, "plan": [], "cost": 0.0}

func plan(start_state: Dictionary, goal_state: Dictionary) -> Array[String]:
	var out: Array[String] = []
	for step_name in plan_with_status(start_state, goal_state)["plan"]:
		out.append(str(step_name))
	return out
