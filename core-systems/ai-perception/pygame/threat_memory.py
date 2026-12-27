# Swarm Game Script Library | AI Vision Cone and Threat Memory Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for vision_cone.py.

class ThreatMemory:
    def __init__(self):
        self._scores = {}

    def add(self, actor_id, amount):
        self._scores[actor_id] = self._scores.get(actor_id, 0.0) + max(0.0, amount)

    def top(self):
        return max(self._scores, key=self._scores.get) if self._scores else ""
