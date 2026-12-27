# Swarm Game Script Library | Adjacency Tile Solver (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use tile_solver.gd alongside adjacency_rules.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name TileSolver

static func lowest_entropy_index(candidates: Array) -> int:
	var best_idx: int = -1
	var best_count: int = 999999
	for i in range(candidates.size()):
		var c: Array = candidates[i]
		if c.size() > 1 and c.size() < best_count:
			best_count = c.size()
			best_idx = i
	return best_idx
