# Swarm Game Script Library | Finite State Machine Base State (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Subclass abstract StateBase and optionally override on_update() for menus, gameplay, pause, or AI behaviors.
#   2. Register subclasses with StateMachine.add_state().

from abc import ABC, ABCMeta, abstractmethod
from typing import Any, Dict, Optional


class _StateMeta(ABCMeta):
    def __new__(mcls, name, bases, namespace, **kwargs):
        cls = super().__new__(mcls, name, bases, namespace, **kwargs)
        if any(getattr(base, "_swarm_state_base", False) for base in bases):
            abstracts = set(cls.__abstractmethods__)
            abstracts.discard("_swarm_abstract_state")
            cls.__abstractmethods__ = frozenset(abstracts)
        return cls


class StateBase(ABC, metaclass=_StateMeta):
    _swarm_state_base = True

    @abstractmethod
    def _swarm_abstract_state(self) -> None:
        pass

    name: str = "base"

    def on_enter(self, context: Dict[str, Any], payload: Optional[Dict[str, Any]] = None) -> None:
        pass

    def on_update(self, context: Dict[str, Any], dt: float) -> Optional[str]:
        return None

    def on_exit(self, context: Dict[str, Any]) -> None:
        pass
