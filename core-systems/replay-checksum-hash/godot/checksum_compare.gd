# Swarm Game Script Library | Deterministic State Checksum Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for state_checksum.gd.

extends RefCounted
class_name ChecksumCompare

static func matches(expected: int, actual: int) -> bool:
	return (expected & 0xffffffff) == (actual & 0xffffffff)
