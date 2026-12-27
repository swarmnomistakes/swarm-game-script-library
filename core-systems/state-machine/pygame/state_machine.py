# Swarm Game Script Library | Modular Finite State Machine (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import StateMachine from state_machine.py and register StateBase instances.
#   2. Headless check: python state_machine.py --smoke-test.

import argparse
from typing import Any, Dict, List, Optional, Tuple


class StateMachine:
    def __init__(self, context: Optional[Dict[str, Any]] = None) -> None:
        self.context: Dict[str, Any] = context if context is not None else {}
        self._states: Dict[str, Any] = {}
        self.current_name: str = ""
        self.current_state: Any = None
        self.history: List[Tuple[str, str]] = []

    def add_state(self, name: str, state: Any) -> None:
        self._states[name] = state

    def transition(self, target: str, payload: Optional[Dict[str, Any]] = None) -> bool:
        if target not in self._states:
            return False
        prev = self.current_name
        if self.current_state is not None and hasattr(self.current_state, "on_exit"):
            self.current_state.on_exit(self.context)
        self.current_name = target
        self.current_state = self._states[target]
        self.history.append((prev, target))
        if hasattr(self.current_state, "on_enter"):
            self.current_state.on_enter(self.context, payload)
        return True

    def update(self, dt: float) -> None:
        if self.current_state is not None and hasattr(self.current_state, "on_update"):
            next_state = self.current_state.on_update(self.context, dt)
            if isinstance(next_state, str) and next_state:
                self.transition(next_state)


def run_smoke_test() -> None:
    class IdleState:
        def on_enter(self, ctx, payload=None): ctx["entered"] = 1
        def on_update(self, ctx, dt): return "run"
        def on_exit(self, ctx): ctx["exited"] = 1

    class RunState:
        def on_enter(self, ctx, payload=None): ctx["running"] = True
        def on_update(self, ctx, dt): return None
        def on_exit(self, ctx): pass

    fsm = StateMachine()
    fsm.add_state("idle", IdleState())
    fsm.add_state("run", RunState())
    assert fsm.transition("idle") is True
    fsm.update(0.016)
    assert fsm.current_name == "run" and fsm.context.get("running") is True
    print("OK: state_machine")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
