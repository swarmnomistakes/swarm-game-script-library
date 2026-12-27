# Swarm Game Script Library | Delta State Compressor Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for delta_encoder.py.

def pack_float(value, step=0.01):
    return round(float(value) / max(0.0001, float(step)))


def unpack_float(packed, step=0.01):
    return int(packed) * max(0.0001, float(step))
