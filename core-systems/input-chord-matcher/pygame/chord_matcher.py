# Swarm Game Script Library | Chord Combo Matcher (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register chord or sequence definitions, record button presses via press(token, time), and read matched combo ids.
#   2. Zero external dependencies and zero network calls.

import sys
from combo_token import ComboToken


class ChordMatcher:
    """Simultaneous chord and ordered sequence combo matcher."""

    def __init__(self, max_history=16):
        self.max_history = max(4, int(max_history))
        self.history = []
        self.combos = []

    def register_sequence(self, combo_id, sequence, window=0.6):
        self.combos.append({"id": str(combo_id), "kind": "seq", "tokens": list(sequence), "window": float(window)})

    def register_chord(self, combo_id, tokens, window=0.12):
        self.combos.append({"id": str(combo_id), "kind": "chord", "tokens": set(tokens), "window": float(window)})

    def press(self, token, timestamp):
        self.history.append(ComboToken(token, timestamp))
        if len(self.history) > self.max_history:
            self.history.pop(0)
        matched = []
        ordered = sorted(self.combos, key=lambda c: len(c["tokens"]), reverse=True)
        for c in ordered:
            if c["kind"] == "seq":
                if ComboToken.matches_sequence(self.history, c["tokens"], c["window"]):
                    matched.append(c["id"])
            else:
                recent = {t.name for t in self.history if (timestamp - t.timestamp) <= c["window"]}
                if c["tokens"].issubset(recent):
                    matched.append(c["id"])
        return matched


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    cm = ChordMatcher()
    cm.register_sequence("hadouken", ["down", "right", "punch"], window=0.5)
    cm.register_chord("grab", ["light", "heavy"], window=0.1)
    assert cm.press("down", 0.0) == []
    assert cm.press("right", 0.1) == []
    assert "hadouken" in cm.press("punch", 0.25)
    cm.press("light", 1.0)
    assert "grab" in cm.press("heavy", 1.05)
    print("OK input-chord-matcher")
