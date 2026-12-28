# Swarm Game Script Library | Generic Object Pool (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use object_pool.py alongside pool_ttl_tracker.py in your pygame project.
# 2. Run headless check: python3 object_pool.py --smoke-test

import sys


class ObjectPool:
    def __init__(self, factory, prewarm=0):
        self._factory = factory
        self._available = []
        self._pooled_ids = set()
        for _ in range(max(0, prewarm)):
            obj = factory()
            self._available.append(obj)
            self._pooled_ids.add(id(obj))

    def acquire(self):
        if self._available:
            obj = self._available.pop()
            self._pooled_ids.discard(id(obj))
            return obj
        return self._factory()

    def release(self, item):
        if item is None or id(item) in self._pooled_ids:
            return False
        self._pooled_ids.add(id(item))
        self._available.append(item)
        return True

    def available_count(self):
        return len(self._available)


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    p = ObjectPool(lambda: {"x": 0}, 2)
    a = p.acquire()
    assert p.release(a) is True
    assert p.release(a) is False
    assert p.available_count() == 2
    print("object_pool smoke test ok")
