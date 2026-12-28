# Swarm Game Script Library | AI Vision Cone and Threat Memory Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for vision_cone.py.

class ThreatMemory:
    def __init__(self):
        self._scores = {}

    def add(self, actor_id, amount):
        self._scores[actor_id] = self._scores.get(actor_id, 0.0) + max(0.0, float(amount))

    def decay(self, dt, rate=5.0):
        for k in list(self._scores.keys()):
            v = self._scores[k] - float(rate) * float(dt)
            if v <= 0.0:
                del self._scores[k]
            else:
                self._scores[k] = v

    def top(self):
        return max(self._scores, key=self._scores.get) if self._scores else ""
