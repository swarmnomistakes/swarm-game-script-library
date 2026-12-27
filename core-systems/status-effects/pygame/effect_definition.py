# Swarm Game Script Library | Status Effect Stacker Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for status_effect_tracker.py.

class EffectDefinition:
    def __init__(self, effect_id, max_stacks=5, tick_interval=1.0, value_per_tick=5.0):
        self.effect_id = effect_id
        self.max_stacks = max_stacks
        self.tick_interval = tick_interval
        self.value_per_tick = value_per_tick
