# Swarm Game Script Library | Deterministic Seeded PRNG Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for seeded_rng.gd.

extends RefCounted
class_name RngState

static func save(rng: SeededRng) -> int:
	return rng.state

static func restore(rng: SeededRng, saved_state: int) -> void:
	rng.state = saved_state & 0xffffffff
