# Swarm Game Script Library | Grid A* Pathfinding (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use grid_astar.gd alongside grid_heuristic.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name GridAstar

static func find_path(start: Vector2i, goal: Vector2i, width: int, height: int, blocked: Dictionary) -> Array[Vector2i]:
	if width <= 0 or height <= 0:
		return []
	if GridHeuristic.is_blocked(start, width, height, blocked) or GridHeuristic.is_blocked(goal, width, height, blocked):
		return []
	var open_set: Array[Vector2i] = [start]
	var came_from: Dictionary = {}
	var g_score: Dictionary = {start: 0}
	while not open_set.is_empty():
		var best_idx: int = 0
		var best_f: int = int(g_score.get(open_set[0], 999999)) + GridHeuristic.manhattan(open_set[0], goal)
		for i in range(1, open_set.size()):
			var f: int = int(g_score.get(open_set[i], 999999)) + GridHeuristic.manhattan(open_set[i], goal)
			if f < best_f:
				best_f = f
				best_idx = i
		var current: Vector2i = open_set[best_idx]
		open_set.remove_at(best_idx)
		if current == goal:
			var path: Array[Vector2i] = [current]
			while came_from.has(current):
				current = came_from[current]
				path.append(current)
			path.reverse()
			return path
		for n in GridHeuristic.neighbors4(current, width, height):
			if GridHeuristic.is_blocked(n, width, height, blocked):
				continue
			var tentative_g: int = int(g_score[current]) + 1
			if tentative_g < int(g_score.get(n, 999999)):
				came_from[n] = current
				g_score[n] = tentative_g
				if not open_set.has(n):
					open_set.append(n)
	return []
