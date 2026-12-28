# Swarm Game Script Library | GOAP Mini Planner Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Define actions with add_action(name, cost, preconditions, effects), then call plan(start_state, goal_state) to retrieve the lowest-cost plan or plan_with_status(start_state, goal_state) to also read the planning status.
#   2. Zero external dependencies and zero network calls.

class GoapWorldState:
    """Immutable world-state flag helpers for GOAP planning."""

    @staticmethod
    def matches(state, requirements):
        for k, v in requirements.items():
            if state.get(k) != v:
                return False
        return True

    @staticmethod
    def apply_effects(state, effects):
        nxt = dict(state)
        nxt.update(effects)
        return nxt

    @staticmethod
    def mismatch_count(state, goal):
        return sum(1 for k, v in goal.items() if state.get(k) != v)

    @staticmethod
    def key(state):
        return tuple(sorted(state.items()))
