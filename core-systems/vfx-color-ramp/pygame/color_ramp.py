# Swarm Game Script Library | Multi-Stop Color Ramp (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use color_ramp.py alongside color_blend.py in your pygame project.
# 2. Run headless check: python3 color_ramp.py --smoke-test

import sys


def sample_ramp(stops, t):
    if not stops:
        return (1.0, 1.0, 1.0)
    x = max(0.0, min(1.0, float(t)))
    if x <= stops[0][0]:
        return stops[0][1]
    for i in range(len(stops) - 1):
        pa, ca = stops[i]
        pb, cb = stops[i + 1]
        if pa <= x <= pb:
            u = (x - pa) / max(0.0001, pb - pa)
            return tuple(ca[k] + (cb[k] - ca[k]) * u for k in range(3))
    return stops[-1][1]


def _smoke_test():
    c = sample_ramp([(0.0, (0.0, 0.0, 0.0)), (1.0, (1.0, 0.5, 0.0))], 0.5)
    assert abs(c[0] - 0.5) < 1e-6 and abs(c[1] - 0.25) < 1e-6
    print("OK: ColorRamp smoke test passed")


if __name__ == "__main__":
    if "--smoke-test" in sys.argv:
        _smoke_test()
