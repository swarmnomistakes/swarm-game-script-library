# Swarm Game Script Library | Utility Curve Evaluator (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register actions with register_action(name, considerations), then call select_best(context) to rank decisions. Curve evaluation uses evaluate(x, kind, slope, exponent, midpoint); the exponential curve is (exp(k * v) - 1) / (exp(k) - 1), with k equal to the greater of 0.01 and slope * 4 and v clamped to [0, 1]. Unknown curve names raise ValueError.
#   2. Zero external dependencies and zero network calls.

import sys
from response_curves import ResponseCurves


class UtilityCurve:
    """Compensated multiplicative utility AI action scorer."""

    def __init__(self):
        self.actions = {}

    def register_action(self, name, considerations):
        self.actions[str(name)] = list(considerations)

    def score_action(self, name, context):
        items = self.actions.get(name, [])
        if not items:
            return 0.0
        product = 1.0
        for cons in items:
            raw = float(context.get(cons["key"], 0.0))
            norm = ResponseCurves.evaluate(
                raw,
                kind=cons.get("kind", "linear"),
                slope=cons.get("slope", 1.0),
                exponent=cons.get("exponent", 2.0),
                midpoint=cons.get("midpoint", 0.5),
            )
            product *= norm
            if product <= 0.0:
                return 0.0
        return ResponseCurves.compensate(product, len(items))

    def select_best(self, context):
        best_name = None
        best_score = -1.0
        for name in sorted(self.actions.keys()):
            s = self.score_action(name, context)
            if s > best_score:
                best_score = s
                best_name = name
        return (best_name, max(0.0, best_score))


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    ai = UtilityCurve()
    ai.register_action("heal", [{"key": "low_hp", "kind": "quadratic", "exponent": 1.5}])
    ai.register_action("attack", [{"key": "ammo", "kind": "linear"}])
    choice, score = ai.select_best({"low_hp": 0.9, "ammo": 0.4})
    assert choice == "heal" and score > 0.7
    print("OK ai-utility-curve", choice, round(score, 3))
