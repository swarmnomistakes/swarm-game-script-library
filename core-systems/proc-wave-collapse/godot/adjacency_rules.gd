# Swarm Game Script Library | Adjacency Tile Solver Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for tile_solver.gd.

extends RefCounted
class_name AdjacencyRules

static func filter_allowed(cell_opts: Array, neighbor_allowed: Array) -> Array:
	var out: Array = []
	for item in cell_opts:
		if neighbor_allowed.has(item):
			out.append(item)
	return out
