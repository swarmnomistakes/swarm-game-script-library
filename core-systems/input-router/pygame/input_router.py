# Swarm Game Script Library | Unified Input Action Router (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import InputRouter and feed key down/up codes from your Pygame event loop.
#   2. Headless check: python input_router.py --smoke-test.

import argparse
import math
from typing import Dict, List, Set, Tuple


class InputRouter:
    def __init__(self, buffer_seconds: float = 0.14) -> None:
        self.buffer_seconds = max(0.01, float(buffer_seconds))
        self.bindings: Dict[str, List[int]] = {
            "left": [ord("a")], "right": [ord("d")],
            "up": [ord("w")], "down": [ord("s")],
            "jump": [ord(" ")], "action": [ord("e")],
        }
        self.held_keys: Set[int] = set()
        self.buffers: Dict[str, float] = {}

    def bind(self, action: str, key_codes: List[int]) -> None:
        self.bindings[action] = list(key_codes)

    def on_key_down(self, key_code: int) -> None:
        if key_code not in self.held_keys:
            self.held_keys.add(key_code)
            for action, codes in self.bindings.items():
                if key_code in codes:
                    self.buffers[action] = self.buffer_seconds

    def on_key_up(self, key_code: int) -> None:
        self.held_keys.discard(key_code)

    def tick(self, dt: float) -> None:
        step = max(0.0, float(dt))
        expired = [k for k, ttl in self.buffers.items() if ttl - step <= 0.0]
        for k in list(self.buffers.keys()):
            self.buffers[k] -= step
        for k in expired:
            self.buffers.pop(k, None)

    def is_held(self, action: str) -> bool:
        return any(code in self.held_keys for code in self.bindings.get(action, []))

    def consume_buffered(self, action: str) -> bool:
        if action in self.buffers:
            del self.buffers[action]
            return True
        return False

    def get_move_vector(self) -> Tuple[float, float]:
        x = (1.0 if self.is_held("right") else 0.0) - (1.0 if self.is_held("left") else 0.0)
        y = (1.0 if self.is_held("down") else 0.0) - (1.0 if self.is_held("up") else 0.0)
        mag = math.hypot(x, y)
        return (x / mag, y / mag) if mag > 1.0 else (x, y)


def run_smoke_test() -> None:
    router = InputRouter(buffer_seconds=0.15)
    router.on_key_down(ord("d"))
    router.on_key_down(ord("w"))
    vx, vy = router.get_move_vector()
    assert abs(math.hypot(vx, vy) - 1.0) < 1e-6
    router.on_key_down(ord(" "))
    router.tick(0.05)
    assert router.consume_buffered("jump") is True and router.consume_buffered("jump") is False
    print("OK: input_router")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
