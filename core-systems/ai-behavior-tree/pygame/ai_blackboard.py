# Swarm Game Script Library | Behavior Tree Runner Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for behavior_tree_runner.py.

class AiBlackboard:
    def __init__(self):
        self._data = {}

    def set(self, key, value):
        self._data[key] = value

    def get(self, key, fallback=None):
        return self._data.get(key, fallback)

    def has(self, key):
        return key in self._data
