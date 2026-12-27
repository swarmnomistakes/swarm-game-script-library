# Swarm Game Script Library | Blackboard State Cache (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Write agent facts via set_value(key, value, ttl), call tick(dt) to expire stale keys, and poll drain_dirty() for changes.
#   2. Zero external dependencies and zero network calls.

import sys
from blackboard_entry import BlackboardEntry


class BlackboardCache:
    """Scoped AI blackboard cache with TTL expiration and dirty-key tracking."""

    def __init__(self):
        self._entries = {}
        self._dirty = set()

    def set_value(self, key, value, ttl=None):
        k = str(key)
        prev = self._entries.get(k)
        self._entries[k] = BlackboardEntry(value, ttl)
        if prev is None or prev.value != value:
            self._dirty.add(k)

    def get_value(self, key, default=None):
        entry = self._entries.get(str(key))
        return default if entry is None else entry.value

    def tick(self, dt):
        expired = [k for k, entry in self._entries.items() if entry.tick(dt)]
        for k in expired:
            del self._entries[k]
            self._dirty.add(k)
        return expired

    def drain_dirty(self):
        keys = sorted(self._dirty)
        self._dirty.clear()
        return keys

    def snapshot(self):
        return {k: e.value for k, e in self._entries.items()}


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    bb = BlackboardCache()
    bb.set_value("target", "door_a", ttl=1.0)
    bb.set_value("alert", True)
    assert bb.get_value("target") == "door_a"
    assert "target" in bb.drain_dirty()
    expired = bb.tick(1.5)
    assert expired == ["target"] and bb.get_value("target") is None
    print("OK ai-blackboard-cache", bb.snapshot())
