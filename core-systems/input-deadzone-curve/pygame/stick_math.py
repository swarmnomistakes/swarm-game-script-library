# Swarm Game Script Library | Analog Deadzone Curve Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Configure inner/outer deadzone, exponent, and radial or axial mode, then pass raw stick coordinates into process(raw_x, raw_y, dt).
#   2. Zero external dependencies and zero network calls.

import math


class StickMath:
    """Radial and axial deadzone remapping and response-exponent curve utilities."""

    @staticmethod
    def apply_radial_deadzone(x, y, inner=0.15, outer=0.95):
        mag = math.hypot(x, y)
        if mag <= inner or mag <= 1e-9:
            return (0.0, 0.0)
        span = max(1e-6, outer - inner)
        norm = min(1.0, (mag - inner) / span)
        return ((x / mag) * norm, (y / mag) * norm)

    @staticmethod
    def apply_axial_deadzone(x, y, inner=0.15, outer=0.95):
        span = max(1e-6, outer - inner)
        def axis(v):
            av = abs(float(v))
            if av <= inner or av <= 1e-9:
                return 0.0
            norm = min(1.0, (av - inner) / span)
            return math.copysign(norm, v)
        return (axis(x), axis(y))

    @staticmethod
    def apply_exponent(x, y, exponent=1.5):
        mag = math.hypot(x, y)
        if mag <= 1e-9:
            return (0.0, 0.0)
        curved = math.pow(min(1.0, mag), max(0.1, float(exponent)))
        return ((x / mag) * curved, (y / mag) * curved)
