# Swarm Game Script Library | Deterministic State Checksum (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use state_checksum.gd alongside checksum_compare.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name StateChecksum

static func fnv1a_32(values: Array[int]) -> int:
	var h: int = 2166136261
	for v in values:
		h = ((h ^ (v & 0xffffffff)) * 16777619) & 0xffffffff
	return h
