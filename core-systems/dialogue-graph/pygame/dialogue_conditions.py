# Swarm Game Script Library | Branching Dialogue Graph Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for dialogue_runner.py.

def matches_flags(required, flags):
    return all(flags.get(k) == v for k, v in (required or {}).items())
