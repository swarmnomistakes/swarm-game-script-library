# Swarm Game Script Library | BSP Dungeon Splitter (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use bsp_dungeon.gd alongside corridor_carver.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name BspDungeon

static func generate_rooms(width: int, height: int, min_size: int = 8, seed_val: int = 42) -> Array[Rect2i]:
	var rng := RandomNumberGenerator.new()
	rng.seed = seed_val
	var leaves: Array[Rect2i] = [Rect2i(1, 1, max(4, width - 2), max(4, height - 2))]
	var i: int = 0
	while i < leaves.size():
		var r: Rect2i = leaves[i]
		var split_h: bool = r.size.y > r.size.x
		if split_h and r.size.y >= min_size * 2:
			var cut: int = rng.randi_range(min_size, r.size.y - min_size)
			leaves[i] = Rect2i(r.position.x, r.position.y, r.size.x, cut)
			leaves.append(Rect2i(r.position.x, r.position.y + cut, r.size.x, r.size.y - cut))
		elif not split_h and r.size.x >= min_size * 2:
			var cut: int = rng.randi_range(min_size, r.size.x - min_size)
			leaves[i] = Rect2i(r.position.x, r.position.y, cut, r.size.y)
			leaves.append(Rect2i(r.position.x + cut, r.position.y, r.size.x - cut, r.size.y))
		else:
			i += 1
	var rooms: Array[Rect2i] = []
	for leaf in leaves:
		rooms.append(leaf.grow(-1))
	return rooms
