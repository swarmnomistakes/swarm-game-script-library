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

static func has_contradiction(candidates: Array) -> bool:
	for c in candidates:
		if (c as Array).is_empty():
			return true
	return false

static func solve_grid(width: int, height: int, all_tiles: Array, adjacency: Dictionary, seed_val: int = 1) -> Dictionary:
	if width <= 0 or height <= 0 or all_tiles.is_empty():
		return {"ok": false, "grid": [], "contradiction": 0}
	var mutual: Dictionary = {}
	for tile in all_tiles:
		var neighbors: Array = []
		for neighbor in adjacency.get(tile, []):
			if adjacency.get(neighbor, []).has(tile):
				neighbors.append(neighbor)
		mutual[tile] = neighbors
	adjacency = mutual
	var rng := RandomNumberGenerator.new()
	rng.seed = seed_val
	var cells: Array = []
	for _i in range(width * height):
		cells.append(all_tiles.duplicate())
	var init_q: Array[int] = []
	for idx0 in range(cells.size()):
		init_q.append(idx0)
	while not init_q.is_empty():
		var cur0: int = init_q.pop_front()
		var cx0: int = cur0 % width
		var cy0: int = cur0 / width
		var allowed0: Array = []
		for tile0 in cells[cur0]:
			for nb0 in adjacency.get(tile0, []):
				if not allowed0.has(nb0):
					allowed0.append(nb0)
		for d0 in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
			var nx0: int = cx0 + d0.x
			var ny0: int = cy0 + d0.y
			if nx0 < 0 or ny0 < 0 or nx0 >= width or ny0 >= height:
				continue
			var nidx0: int = ny0 * width + nx0
			var filt0: Array = AdjacencyRules.filter_allowed(cells[nidx0], allowed0)
			if filt0.is_empty():
				return {"ok": false, "grid": [], "contradiction": nidx0}
			if filt0.size() < (cells[nidx0] as Array).size():
				cells[nidx0] = filt0
				init_q.append(nidx0)
	while true:
		if has_contradiction(cells):
			return {"ok": false, "grid": []}
		var idx: int = lowest_entropy_index(cells)
		if idx == -1:
			break
		var opts: Array = cells[idx]
		var chosen: Variant = opts[rng.randi() % opts.size()]
		cells[idx] = [chosen]
		var queue: Array[int] = [idx]
		while not queue.is_empty():
			var cur: int = queue.pop_front()
			var cx: int = cur % width
			var cy: int = cur / width
			var allowed: Array = []
			for tile in cells[cur]:
				for nb_tile in adjacency.get(tile, []):
					if not allowed.has(nb_tile):
						allowed.append(nb_tile)
			for d in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
				var nx: int = cx + d.x
				var ny: int = cy + d.y
				if nx < 0 or ny < 0 or nx >= width or ny >= height:
					continue
				var nidx: int = ny * width + nx
				var filtered: Array = AdjacencyRules.filter_allowed(cells[nidx], allowed)
				if filtered.is_empty():
					return {"ok": false, "grid": [], "contradiction": nidx}
				if filtered.size() < (cells[nidx] as Array).size():
					cells[nidx] = filtered
					queue.append(nidx)
	var out: Array = []
	for c in cells:
		out.append(c[0])
	return {"ok": true, "grid": out}
