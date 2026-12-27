# Swarm Game Script Library | Deterministic State Checksum Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for state_checksum.py.

def matches(expected, actual):
    return (int(expected) & 0xFFFFFFFF) == (int(actual) & 0xFFFFFFFF)
