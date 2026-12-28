# Swarm Game Script Library | GOAP Mini Planner (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Define actions with add_action(name, cost, preconditions, effects), then call plan(start_state, goal_state) to retrieve the lowest-cost plan or plan_with_status(start_state, goal_state) to also read the planning status.
#   2. Zero external dependencies and zero network calls.

import heapq
import sys
from goap_world_state import GoapWorldState


class GoapPlanner:
    """Lowest-cost Goal-Oriented Action Planning solver (uniform-cost / Dijkstra search)."""

    STATUS_OK = "ok"
    STATUS_ALREADY_SATISFIED = "already_satisfied"
    STATUS_NO_PLAN = "no_plan"
    STATUS_NODE_LIMIT = "node_limit"

    def __init__(self, actions=None, max_nodes=256):
        self.actions = list(actions or [])
        self.max_nodes = max(1, int(max_nodes))
        self.last_status = self.STATUS_NO_PLAN

    def add_action(self, name, cost, preconditions, effects):
        self.actions.append({
            "name": str(name),
            "cost": max(0.01, float(cost)),
            "preconditions": dict(preconditions),
            "effects": dict(effects),
        })

    def plan_with_status(self, start_state, goal_state):
        if GoapWorldState.matches(start_state, goal_state):
            self.last_status = self.STATUS_ALREADY_SATISFIED
            return {"status": self.STATUS_ALREADY_SATISFIED, "plan": [], "cost": 0.0}
        start_key = GoapWorldState.key(start_state)
        counter = 0
        # Admissible heuristic h=0 (Dijkstra) guarantees lowest-cost plan for any positive action costs
        heap = [(0.0, counter, start_state, [])]
        best_cost = {start_key: 0.0}
        expanded = 0
        while heap:
            g, _, state, path = heapq.heappop(heap)
            skey = GoapWorldState.key(state)
            if g > best_cost.get(skey, float("inf")) + 1e-12:
                continue
            if GoapWorldState.matches(state, goal_state):
                self.last_status = self.STATUS_OK
                return {"status": self.STATUS_OK, "plan": list(path), "cost": g}
            expanded += 1
            if expanded > self.max_nodes:
                self.last_status = self.STATUS_NODE_LIMIT
                return {"status": self.STATUS_NODE_LIMIT, "plan": [], "cost": 0.0}
            for act in self.actions:
                if not GoapWorldState.matches(state, act["preconditions"]):
                    continue
                nxt = GoapWorldState.apply_effects(state, act["effects"])
                nkey = GoapWorldState.key(nxt)
                ng = g + act["cost"]
                if ng + 1e-12 < best_cost.get(nkey, float("inf")):
                    best_cost[nkey] = ng
                    counter += 1
                    heapq.heappush(heap, (ng, counter, nxt, path + [act["name"]]))
        self.last_status = self.STATUS_NO_PLAN
        return {"status": self.STATUS_NO_PLAN, "plan": [], "cost": 0.0}

    def plan(self, start_state, goal_state):
        return self.plan_with_status(start_state, goal_state)["plan"]


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    p = GoapPlanner()
    p.add_action("direct", 0.9, {}, {"a": True, "b": True})
    p.add_action("first", 0.1, {}, {"a": True})
    p.add_action("second", 0.1, {"a": True}, {"b": True})
    res = p.plan_with_status({}, {"a": True, "b": True})
    assert res["status"] == GoapPlanner.STATUS_OK and res["plan"] == ["first", "second"] and abs(res["cost"] - 0.2) < 1e-9
    print("OK: GoapPlanner smoke test passed")
