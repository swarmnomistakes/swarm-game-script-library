# Swarm Game Script Library | Combat Damage and I-Frames (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use damage_calculator.py alongside iframe_timer.py in your pygame project.
# 2. Run headless check: python3 damage_calculator.py --smoke-test

import sys


def compute_damage(raw_damage, armor=0.0, crit_mult=1.0):
    if raw_damage <= 0:
        return 0.0
    scaled = raw_damage * max(1.0, crit_mult)
    return max(1.0, scaled * (100.0 / (100.0 + max(0.0, armor))))


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    assert abs(compute_damage(100.0, 100.0, 1.0) - 50.0) < 0.01
    print("damage_calculator smoke test ok")
