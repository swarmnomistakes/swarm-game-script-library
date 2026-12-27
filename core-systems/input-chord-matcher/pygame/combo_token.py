# Swarm Game Script Library | Chord Combo Matcher Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register chord or sequence definitions, record button presses via press(token, time), and read matched combo ids.
#   2. Zero external dependencies and zero network calls.

class ComboToken:
    """Timestamped button event and sequence matching helpers."""

    def __init__(self, name, timestamp):
        self.name = str(name)
        self.timestamp = float(timestamp)

    @staticmethod
    def matches_sequence(history, sequence, max_window):
        if len(history) < len(sequence) or not sequence:
            return False
        tail = history[-len(sequence):]
        if [t.name for t in tail] != list(sequence):
            return False
        return (tail[-1].timestamp - tail[0].timestamp) <= float(max_window)
