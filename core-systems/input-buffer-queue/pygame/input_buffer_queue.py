# Swarm Game Script Library | Coyote and Input Buffer Queue (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Call push(action) on press, update(dt, grounded) each tick, and consume(action) when your state allows execution.
#   2. Zero external dependencies and zero network calls.

import sys
from coyote_timer import CoyoteTimer


class InputBufferQueue:
    """Action input buffer queue paired with a coyote-time grace timer."""

    def __init__(self, buffer_window=0.15, coyote_window=0.12):
        self.buffer_window = max(0.0, float(buffer_window))
        self.coyote = CoyoteTimer(coyote_window)
        self._buffered = {}

    def push(self, action):
        self._buffered[str(action)] = self.buffer_window

    def update(self, dt, grounded):
        dt = max(0.0, float(dt))
        self.coyote.update(dt, grounded)
        expired = []
        for k in list(self._buffered.keys()):
            self._buffered[k] -= dt
            if self._buffered[k] <= 0.0:
                expired.append(k)
                del self._buffered[k]
        return expired

    def consume(self, action):
        k = str(action)
        if k in self._buffered:
            del self._buffered[k]
            return True
        return False

    def try_coyote_jump(self, action="jump"):
        if self.coyote.is_active() and self.consume(action):
            self.coyote.consume()
            return True
        return False


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    q = InputBufferQueue(buffer_window=0.15, coyote_window=0.12)
    q.update(0.016, True)
    q.update(0.05, False)
    q.push("jump")
    assert q.try_coyote_jump("jump") is True
    assert q.try_coyote_jump("jump") is False
    print("OK input-buffer-queue")
