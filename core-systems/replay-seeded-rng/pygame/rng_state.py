# Swarm Game Script Library | Deterministic Seeded PRNG Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for seeded_rng.py.

def save_state(rng):
    return int(rng.state) & 0xFFFFFFFF


def restore_state(rng, saved):
    rng.state = int(saved) & 0xFFFFFFFF
