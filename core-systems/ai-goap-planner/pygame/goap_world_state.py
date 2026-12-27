# Swarm Game Script Library | GOAP Mini Planner Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Define actions with preconditions, effects, and cost, then call plan(start_state, goal_state) to retrieve an ordered plan.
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
