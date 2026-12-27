# Swarm Game Script Library | Branching Dialogue Graph Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for dialogue_runner.gd.

extends RefCounted
class_name DialogueConditions

static func matches(requirements: Dictionary, flags: Dictionary) -> bool:
	for k in requirements.keys():
		if flags.get(k) != requirements[k]:
			return false
	return true
