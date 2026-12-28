# Swarm Game Script Library | Directional Charge Detector Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Pass normalized stick or d-pad axes into update(x, y, dt) and check consume_charge_release(direction) for eight-way charge moves. A brief neutral input preserves an unfinished charge within the configured grace window.
#   2. Zero external dependencies and zero network calls.

import math


class DirectionQuantizer:
    """Quantizes 2D axes into cardinal or 8-way direction labels."""

    @staticmethod
    def to_cardinal(x, y, threshold=0.35):
        if abs(x) < threshold and abs(y) < threshold:
            return "neutral"
        if abs(x) >= abs(y):
            return "right" if x > 0 else "left"
        return "up" if y > 0 else "down"

    @staticmethod
    def to_sector_8(x, y, threshold=0.35):
        if math.hypot(x, y) < threshold:
            return "neutral"
        angle = math.atan2(y, x)
        idx = int(round(angle / (math.pi / 4.0))) % 8
        names = ["right", "up_right", "up", "up_left", "left", "down_left", "down", "down_right"]
        return names[idx]
