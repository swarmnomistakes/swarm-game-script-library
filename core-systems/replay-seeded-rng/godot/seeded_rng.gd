# Swarm Game Script Library | Deterministic Seeded PRNG (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use seeded_rng.gd alongside rng_state.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name SeededRng

var state: int = 1

func _init(seed_val: int = 1) -> void:
	state = seed_val & 0xffffffff

func next_u32() -> int:
	state = (state * 1664525 + 1013904223) & 0xffffffff
	return state

func next_float() -> float:
	return float(next_u32()) / 4294967296.0
