# Swarm Game Script Library | Blackboard State Cache Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Write agent facts via set_value(key, value, ttl, scope), update counters via increment(key, amount, ttl, scope) and decrement(key, amount, ttl, scope), call tick(dt) to expire stale keys, and poll drain_dirty() for changes. Use snapshot_scopes() to read all named scopes separately. Combined snapshots keep unscoped values when a named scope has the same name.
#   2. Zero external dependencies and zero network calls.

class BlackboardEntry:
    """Single blackboard record with optional TTL countdown."""

    def __init__(self, value, ttl=None):
        self.value = value
        self.ttl = None if ttl is None else max(0.0, float(ttl))

    def tick(self, dt):
        if self.ttl is None:
            return False
        self.ttl -= max(0.0, float(dt))
        return self.ttl <= 0.0
