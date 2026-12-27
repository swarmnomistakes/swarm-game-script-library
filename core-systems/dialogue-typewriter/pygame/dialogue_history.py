# Swarm Game Script Library | Dialogue Typewriter Reveal Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for typewriter_reveal.py.

class DialogueHistory:
    def __init__(self, limit=50):
        self.limit = limit
        self.entries = []

    def record(self, speaker, text):
        self.entries.append({"speaker": speaker, "text": text})
        if len(self.entries) > self.limit:
            self.entries.pop(0)
