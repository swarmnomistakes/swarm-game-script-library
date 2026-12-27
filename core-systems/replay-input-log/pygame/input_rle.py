# Swarm Game Script Library | Replay Input Logger Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for input_recorder.py.

def decode_rle(runs):
    frames = []
    for mask, count in runs:
        frames.extend([mask] * int(count))
    return frames
