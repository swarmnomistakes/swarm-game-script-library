# Swarm Game Script Library | Finite State Machine Base State (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Subclass StateBase for menus, gameplay, pause, or AI behaviors.
#   2. Register subclasses with StateMachine.add_state().

from typing import Any, Dict, Optional


class StateBase:
    name: str = "base"

    def on_enter(self, context: Dict[str, Any], payload: Optional[Dict[str, Any]] = None) -> None:
        pass

    def on_update(self, context: Dict[str, Any], dt: float) -> Optional[str]:
        return None

    def on_exit(self, context: Dict[str, Any]) -> None:
        pass
