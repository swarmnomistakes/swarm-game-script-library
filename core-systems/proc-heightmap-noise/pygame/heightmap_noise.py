# Swarm Game Script Library | Seeded Heightmap Noise (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use heightmap_noise.py alongside value_hash.py in your pygame project.
# 2. Run headless check: python3 heightmap_noise.py --smoke-test

import math
import sys


def lattice(ix, iy, seed):
    h = (ix * 374761393 + iy * 668265263 + seed * 1442695041) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0x7FFFFFFF
    return h / 2147483647.0


def sample_2d(x, y, seed=1):
    ix, iy = math.floor(x), math.floor(y)
    fx, fy = x - ix, y - iy
    u = fx * fx * (3.0 - 2.0 * fx)
    v = fy * fy * (3.0 - 2.0 * fy)
    a = lattice(ix, iy, seed) * (1 - u) + lattice(ix + 1, iy, seed) * u
    b = lattice(ix, iy + 1, seed) * (1 - u) + lattice(ix + 1, iy + 1, seed) * u
    return a * (1 - v) + b * v


def fbm(x, y, octaves=4, seed=1):
    total = amp = norm = 0.0
    amp = 0.5
    freq = 1.0
    for _ in range(octaves):
        total += sample_2d(x * freq, y * freq, seed) * amp
        norm += amp
        amp *= 0.5
        freq *= 2.0
    return total / max(0.0001, norm)


def _smoke_test():
    val = fbm(1.5, 2.25, 4, 9)
    assert 0.0 <= val <= 1.0
    print("OK: HeightmapNoise smoke test passed")


if __name__ == "__main__":
    if "--smoke-test" in sys.argv:
        _smoke_test()
