# Swarm Game Script Library | Blackboard State Cache (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Write agent facts via set_value(key, value, ttl, scope), update counters via increment(key, amount, ttl, scope) and decrement(key, amount, ttl, scope), call tick(dt) to expire stale keys, and poll drain_dirty() for changes. Use snapshot_scopes() to read all named scopes separately. Combined snapshots keep unscoped values when a named scope has the same name.
#   2. Zero external dependencies and zero network calls.

import math
import sys
from blackboard_entry import BlackboardEntry


class BlackboardCache:
    """Scoped AI blackboard cache with TTL expiration, numeric counters, and dirty-key tracking."""

    DEFAULT_SCOPE = "global"

    def __init__(self):
        self._scopes = {self.DEFAULT_SCOPE: {}}
        self._dirty = set()

    def _scope_key(self, key, scope):
        s = self.DEFAULT_SCOPE if not scope else str(scope)
        k = str(key)
        return (s, k), (k if s == self.DEFAULT_SCOPE else f"{s}:{k}")

    def set_value(self, key, value, ttl=None, scope=None):
        (s, k), dirty_id = self._scope_key(key, scope)
        bucket = self._scopes.setdefault(s, {})
        prev = bucket.get(k)
        bucket[k] = BlackboardEntry(value, ttl)
        if prev is None or prev.value != value:
            self._dirty.add(dirty_id)

    def get_value(self, key, default=None, scope=None):
        (s, k), _ = self._scope_key(key, scope)
        entry = self._scopes.get(s, {}).get(k)
        return default if entry is None else entry.value

    def increment(self, key, amount=1, ttl=None, scope=None):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)) or not math.isfinite(amount):
            raise TypeError("Counter amount must be a finite number")
        (s, k), dirty_id = self._scope_key(key, scope)
        bucket = self._scopes.setdefault(s, {})
        entry = bucket.get(k)
        if entry is None:
            cur = 0
        else:
            if isinstance(entry.value, bool) or not isinstance(entry.value, (int, float)):
                raise TypeError(f"Blackboard key {dirty_id!r} is non-numeric")
            cur = entry.value
        new_val = cur + amount
        bucket[k] = BlackboardEntry(new_val, ttl if ttl is not None else (entry.ttl if entry else None))
        if new_val != cur or entry is None:
            self._dirty.add(dirty_id)
        return new_val

    def decrement(self, key, amount=1, ttl=None, scope=None):
        return self.increment(key, -amount, ttl=ttl, scope=scope)

    def tick(self, dt):
        expired = []
        for s, bucket in list(self._scopes.items()):
            for k in list(bucket.keys()):
                if bucket[k].tick(dt):
                    del bucket[k]
                    dirty_id = k if s == self.DEFAULT_SCOPE else f"{s}:{k}"
                    self._dirty.add(dirty_id)
                    expired.append(dirty_id)
        return expired

    def drain_dirty(self):
        out = sorted(self._dirty)
        self._dirty.clear()
        return out

    def snapshot(self, scope=None):
        if scope is not None:
            return {k: e.value for k, e in self._scopes.get(str(scope), {}).items()}
        out = {k: e.value for k, e in self._scopes.get(self.DEFAULT_SCOPE, {}).items()}
        for s, sub in self.snapshot_scopes().items():
            if s not in out:
                out[s] = sub
        return out

    def snapshot_scopes(self):
        """Return every nonempty named scope separately, without colliding with unscoped keys."""
        return {
            s: {k: e.value for k, e in bucket.items()}
            for s, bucket in self._scopes.items()
            if s != self.DEFAULT_SCOPE and bucket
        }


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    bc = BlackboardCache()
    bc.set_value("target", "a", scope="ai1")
    bc.set_value("target", "b", scope="ai2")
    assert bc.get_value("target", scope="ai1") == "a" and bc.get_value("target", scope="ai2") == "b"
    assert bc.increment("hits", 2) == 2 and bc.decrement("hits", 1) == 1
    print("OK: BlackboardCache smoke test passed")
