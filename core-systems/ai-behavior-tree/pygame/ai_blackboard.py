# Swarm Game Script Library | Behavior Tree Runner Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for behavior_tree_runner.py.

class AiBlackboard:
    def __init__(self):
        self._data = {}
        self._schema = {}

    def declare(self, key, expected_type, default=None):
        self._schema[key] = expected_type
        if default is not None:
            self.set(key, default)

    def set(self, key, value):
        if key in self._schema:
            expected = self._schema[key]
            if expected is int and isinstance(value, bool):
                raise TypeError(f"AiBlackboard key '{key}' expects int, got bool")
            if not isinstance(value, expected):
                raise TypeError(f"AiBlackboard key '{key}' expects {expected}, got {type(value)}")
        self._data[key] = value

    def get(self, key, fallback=None):
        return self._data.get(key, fallback)

    def has(self, key):
        return key in self._data

    def remove(self, key):
        self._data.pop(key, None)
