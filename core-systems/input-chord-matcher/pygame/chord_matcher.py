# Swarm Game Script Library | Chord Combo Matcher (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register chords with register_chord(combo_id, tokens, window, cooldown) or sequences with register_sequence(combo_id, sequence, window, cooldown), then record button presses via press(token, timestamp) and read matched combo ids. Returns the matched combo id or None.
#   2. Zero external dependencies and zero network calls.

import sys
from combo_token import ComboToken


class ChordMatcher:
    """Simultaneous chord and ordered sequence combo matcher with per-combo cooldowns."""

    def __init__(self, max_history=16):
        self.max_history = max(4, int(max_history))
        self.history = []
        self.combos = []
        self._last_fired = {}

    def register_sequence(self, combo_id, sequence, window=0.6, cooldown=0.0):
        self.combos.append({
            "id": str(combo_id),
            "kind": "seq",
            "tokens": list(sequence),
            "window": float(window),
            "cooldown": max(0.0, float(cooldown)),
        })

    def register_chord(self, combo_id, tokens, window=0.12, cooldown=0.0):
        self.combos.append({
            "id": str(combo_id),
            "kind": "chord",
            "tokens": set(tokens),
            "window": float(window),
            "cooldown": max(0.0, float(cooldown)),
        })

    def _on_cooldown(self, combo, timestamp):
        cd = combo.get("cooldown", 0.0)
        if cd <= 0.0:
            return False
        last = self._last_fired.get(combo["id"])
        return last is not None and (timestamp - last) < cd

    def press(self, token, timestamp):
        ts = float(timestamp)
        tok = ComboToken(token, ts)
        self.history.append(tok)
        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]
        # Longest-match priority
        ordered = sorted(self.combos, key=lambda c: len(c["tokens"]), reverse=True)
        for combo in ordered:
            if self._on_cooldown(combo, ts):
                continue
            if combo["kind"] == "seq":
                if ComboToken.matches_sequence(self.history, combo["tokens"], combo["window"]):
                    del self.history[-len(combo["tokens"]):]
                    self._last_fired[combo["id"]] = ts
                    return combo["id"]
            else:
                req = combo["tokens"]
                if tok.name not in req:
                    continue
                matched_indices = {}
                for idx in range(len(self.history) - 1, -1, -1):
                    item = self.history[idx]
                    if ts - item.timestamp > combo["window"]:
                        break
                    if item.name in req and item.name not in matched_indices:
                        matched_indices[item.name] = idx
                        if len(matched_indices) == len(req):
                            break
                if len(matched_indices) == len(req):
                    self.history = [
                        item for item in self.history
                        if not (item.name in req and ts - item.timestamp <= combo["window"])
                    ]
                    self._last_fired[combo["id"]] = ts
                    return combo["id"]
        return None


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    m = ChordMatcher()
    m.register_chord("ab", ["A", "B"], window=0.12)
    assert m.press("A", 0.0) is None
    assert m.press("B", 0.01) == "ab"
    assert m.press("C", 0.02) is None
    assert m.press("C", 0.03) is None
    print("OK: ChordMatcher smoke test passed")
