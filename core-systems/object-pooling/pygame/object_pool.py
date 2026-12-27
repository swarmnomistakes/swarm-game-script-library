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
        self._available = [factory() for _ in range(max(0, prewarm))]

    def acquire(self):
        return self._available.pop() if self._available else self._factory()

    def release(self, item):
        if item is not None:
            self._available.append(item)


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    p = ObjectPool(lambda: {"x": 0}, 2)
    a = p.acquire()
    p.release(a)
    assert len(p._available) == 2
    print("object_pool smoke test ok")
