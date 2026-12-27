# Swarm Game Script Library | Generic Object Pool Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for object_pool.py.

class PoolTtlTracker:
    def __init__(self):
        self._ttls = {}

    def track(self, item_id, sec):
        self._ttls[item_id] = sec

    def tick(self, dt):
        expired = []
        for k in list(self._ttls.keys()):
            left = self._ttls[k] - dt
            if left <= 0:
                expired.append(k)
                del self._ttls[k]
            else:
                self._ttls[k] = left
        return expired
