# Swarm Game Script Library | Network Snapshot Buffer Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for snapshot_buffer.py.

def interp_delay(tick_rate_hz, buffer_ticks=2):
    return float(buffer_ticks) / max(1.0, float(tick_rate_hz))


def lerp_pair(a, b, alpha):
    t = max(0.0, min(1.0, float(alpha)))
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
