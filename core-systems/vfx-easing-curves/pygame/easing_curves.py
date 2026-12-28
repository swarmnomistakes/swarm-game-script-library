# Swarm Game Script Library | Easing Curve Library (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use easing_curves.py alongside bounce_curves.py in your pygame project.
# 2. Run headless check: python3 easing_curves.py --smoke-test

import math
import sys


def ease_in_out_cubic(t):
    x = max(0.0, min(1.0, float(t)))
    return 4.0 * x ** 3 if x < 0.5 else 1.0 - ((-2.0 * x + 2.0) ** 3) / 2.0


def ease_out_back(t):
    x = max(0.0, min(1.0, float(t)))
    c1 = 1.70158
    c3 = c1 + 1.0
    return 1.0 + c3 * (x - 1.0) ** 3 + c1 * (x - 1.0) ** 2


def ease_in_out_quint(t):
    x = max(0.0, min(1.0, float(t)))
    return 16.0 * x ** 5 if x < 0.5 else 1.0 - ((-2.0 * x + 2.0) ** 5) / 2.0


def ease_out_elastic(t):
    x = max(0.0, min(1.0, float(t)))
    if x == 0.0 or x == 1.0:
        return x
    c4 = (2.0 * math.pi) / 3.0
    return (2.0 ** (-10.0 * x)) * math.sin((x * 10.0 - 0.75) * c4) + 1.0


def _smoke_test():
    assert ease_in_out_cubic(0.0) == 0.0 and abs(ease_in_out_cubic(1.0) - 1.0) < 1e-6
    assert abs(ease_in_out_quint(0.5) - 0.5) < 1e-6
    assert ease_out_elastic(0.0) == 0.0 and ease_out_elastic(1.0) == 1.0
    print("OK: EasingCurves smoke test passed")


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    _smoke_test()
