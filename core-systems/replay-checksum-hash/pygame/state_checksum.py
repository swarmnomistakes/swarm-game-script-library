# Swarm Game Script Library | Deterministic State Checksum (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use state_checksum.py alongside checksum_compare.py in your pygame project.
# 2. Run headless check: python3 state_checksum.py --smoke-test

import sys


def fnv1a_32(values):
    h = 2166136261
    for v in values:
        h = ((h ^ (int(v) & 0xFFFFFFFF)) * 16777619) & 0xFFFFFFFF
    return h


def _smoke_test():
    a = fnv1a_32([10, 20, 30])
    b = fnv1a_32([10, 20, 30])
    c = fnv1a_32([10, 21, 30])
    assert a == b and a != c
    print("OK: StateChecksum smoke test passed")


if __name__ == "__main__":
    if "--smoke-test" in sys.argv:
        _smoke_test()
