# Swarm Game Script Library | Generic Object Pool Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for object_pool.py.

class PoolTtlTracker:
    def __init__(self):
        self._ttls = {}
        self._refs = {}

    def track(self, item_id, sec, item_ref=None):
        self._ttls[item_id] = float(sec)
        if item_ref is not None:
            self._refs[item_id] = item_ref

    def tick(self, dt, pool=None):
        expired = []
        for k in list(self._ttls.keys()):
            left = self._ttls[k] - float(dt)
            if left <= 0:
                expired.append(k)
                if pool is not None and k in self._refs:
                    pool.release(self._refs[k])
                del self._ttls[k]
                self._refs.pop(k, None)
            else:
                self._ttls[k] = left
        return expired
