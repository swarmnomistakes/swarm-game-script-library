# Swarm Game Script Library | Utility Curve Evaluator Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register actions with named considerations and response curves, then call select_best(context) to rank decisions.
#   2. Zero external dependencies and zero network calls.

import math


class ResponseCurves:
    """Normalized [0, 1] response curve primitives for utility AI scoring."""

    @staticmethod
    def clamp01(x):
        return max(0.0, min(1.0, float(x)))

    @staticmethod
    def evaluate(x, kind="linear", slope=1.0, exponent=2.0, midpoint=0.5):
        v = ResponseCurves.clamp01(x)
        if kind == "quadratic":
            return ResponseCurves.clamp01(math.pow(v, max(0.1, float(exponent))))
        if kind == "inverse":
            return 1.0 - v
        if kind == "logistic":
            k = float(slope) * 10.0
            return ResponseCurves.clamp01(1.0 / (1.0 + math.exp(-k * (v - float(midpoint)))))
        if kind == "step":
            return 1.0 if v >= float(midpoint) else 0.0
        return ResponseCurves.clamp01(v * float(slope))

    @staticmethod
    def compensate(score, count):
        if count <= 1 or score <= 0.0:
            return score
        mod_factor = 1.0 - (1.0 / float(count))
        make_up = (1.0 - score) * mod_factor
        return score + (make_up * score)
