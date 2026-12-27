# Swarm Game Script Library | GOAP Mini Planner (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Define actions with preconditions, effects, and cost, then call plan(start_state, goal_state) to retrieve an ordered plan.
#   2. Zero external dependencies and zero network calls.

import heapq
import sys
from goap_world_state import GoapWorldState


class GoapPlanner:
    """Minimal A* Goal-Oriented Action Planning solver."""

    def __init__(self, actions=None, max_nodes=256):
        self.actions = list(actions or [])
        self.max_nodes = max(1, int(max_nodes))

    def add_action(self, name, cost, preconditions, effects):
        self.actions.append({
            "name": str(name),
            "cost": max(0.01, float(cost)),
            "preconditions": dict(preconditions),
            "effects": dict(effects),
        })

    def plan(self, start_state, goal_state):
        start_key = GoapWorldState.key(start_state)
        heap = [(GoapWorldState.mismatch_count(start_state, goal_state), 0.0, 0, start_state, [])]
        best_cost = {start_key: 0.0}
        counter = 1
        visited = 0
        while heap and visited < self.max_nodes:
            _, g, _, state, path = heapq.heappop(heap)
            visited += 1
            if GoapWorldState.matches(state, goal_state):
                return path
            for act in self.actions:
                if not GoapWorldState.matches(state, act["preconditions"]):
                    continue
                nxt = GoapWorldState.apply_effects(state, act["effects"])
                nk = GoapWorldState.key(nxt)
                ng = g + act["cost"]
                if ng < best_cost.get(nk, float("inf")):
                    best_cost[nk] = ng
                    h = GoapWorldState.mismatch_count(nxt, goal_state)
                    heapq.heappush(heap, (ng + h, ng, counter, nxt, path + [act["name"]]))
                    counter += 1
        return []


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    p = GoapPlanner()
    p.add_action("pickup_axe", 1.0, {"has_axe": False}, {"has_axe": True})
    p.add_action("chop_wood", 2.0, {"has_axe": True}, {"has_wood": True})
    plan = p.plan({"has_axe": False, "has_wood": False}, {"has_wood": True})
    assert plan == ["pickup_axe", "chop_wood"], f"Unexpected plan: {plan}"
    print("OK ai-goap-planner", plan)
