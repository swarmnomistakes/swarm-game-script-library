# Swarm Game Script Library | Cellular Automata Cave Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for cellular_cave.gd.

extends RefCounted
class_name CaveRules

static func smooth_pass(grid: Array, w: int, h: int) -> Array:
	var out: Array = []
	for y in range(h):
		var row: Array[int] = []
		for x in range(w):
			if x == 0 or y == 0 or x == w - 1 or y == h - 1:
				row.append(1)
				continue
			var walls: int = 0
			for dy in range(-1, 2):
				for dx in range(-1, 2):
					if dx == 0 and dy == 0:
						continue
					walls += int(grid[y + dy][x + dx])
			row.append(1 if walls >= 5 else (0 if walls <= 3 else int(grid[y][x])))
		out.append(row)
	return out
