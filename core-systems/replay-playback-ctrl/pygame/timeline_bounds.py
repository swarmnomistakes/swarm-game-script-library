# Swarm Game Script Library | Replay Playback Controller Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for playback_controller.py.

def clamp_frame(frame, total):
    if total <= 0:
        return 0
    return max(0, min(int(total) - 1, int(frame)))
