# Swarm Game Script Library | Coyote and Input Buffer Queue Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Call push(action) on press, update(dt, grounded) each tick, and consume(action) when your state allows execution.
#   2. Zero external dependencies and zero network calls.

class CoyoteTimer:
    """Grace-window tracker allowing delayed jump or action triggers after leaving ground."""

    def __init__(self, duration=0.12):
        self.duration = max(0.0, float(duration))
        self.remaining = 0.0

    def update(self, dt, is_valid_surface):
        if is_valid_surface:
            self.remaining = self.duration
        else:
            self.remaining = max(0.0, self.remaining - max(0.0, float(dt)))

    def is_active(self):
        return self.remaining > 0.0

    def consume(self):
        if self.remaining > 0.0:
            self.remaining = 0.0
            return True
        return False
