# Swarm Game Script Library | Deterministic Seeded PRNG (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use seeded_rng.py alongside rng_state.py in your pygame project.
# 2. Run headless check: python3 seeded_rng.py --smoke-test

import sys


class SeededRng:
    def __init__(self, seed=1):
        self.state = int(seed) & 0xFFFFFFFF

    def next_u32(self):
        self.state = (self.state * 1664525 + 1013904223) & 0xFFFFFFFF
        return self.state

    def next_float(self):
        return self.next_u32() / 4294967296.0


def _smoke_test():
    r = SeededRng(99)
    snap = r.state
    first = [r.next_u32() for _ in range(3)]
    r.state = snap
    second = [r.next_u32() for _ in range(3)]
    assert first == second
    print("OK: SeededRng smoke test passed")


if __name__ == "__main__":
    if "--smoke-test" in sys.argv:
        _smoke_test()
