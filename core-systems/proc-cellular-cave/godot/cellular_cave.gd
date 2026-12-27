# Swarm Game Script Library | Cellular Automata Cave (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use cellular_cave.gd alongside cave_rules.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name CellularCave

static func generate(w: int, h: int, fill: float = 0.45, steps: int = 4, seed_val: int = 13) -> Array:
	var rng := RandomNumberGenerator.new()
	rng.seed = seed_val
	var grid: Array = []
	for y in range(h):
		var row: Array[int] = []
		for x in range(w):
			var edge: bool = x == 0 or y == 0 or x == w - 1 or y == h - 1
			row.append(1 if edge or rng.randf() < fill else 0)
		grid.append(row)
	for _s in range(steps):
		grid = CaveRules.smooth_pass(grid, w, h)
	return grid
