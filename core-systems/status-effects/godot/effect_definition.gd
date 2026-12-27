# Swarm Game Script Library | Status Effect Stacker Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for status_effect_tracker.gd.

extends RefCounted
class_name EffectDefinition

var id: String = ""
var max_stacks: int = 5
var tick_interval: float = 1.0
var value_per_tick: float = 5.0
