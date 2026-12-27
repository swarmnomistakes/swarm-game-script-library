# Swarm Game Script Library | Localization Plural Rules (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use plural_selector.py alongside locale_meta.py in your pygame project.
# 2. Run headless check: python3 plural_selector.py --smoke-test

import sys


def pick_plural(count, singular, plural):
    return singular if count == 1 else plural


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    assert pick_plural(1, "coin", "coins") == "coin"
    assert pick_plural(3, "coin", "coins") == "coins"
    print("plural_selector smoke test ok")
