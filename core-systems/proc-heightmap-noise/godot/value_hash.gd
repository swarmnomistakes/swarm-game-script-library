# Swarm Game Script Library | Seeded Heightmap Noise Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for heightmap_noise.gd.

extends RefCounted
class_name ValueHash

static func lattice(ix: int, iy: int, seed_val: int) -> float:
	var h: int = ((ix * 374761393) + (iy * 668265263) + (seed_val * 1442695041)) & 0xFFFFFFFF
	h = (((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF)
	return float(h & 0x7FFFFFFF) / 2147483647.0

static func sample_2d(x: float, y: float, seed_val: int) -> float:
	var ix: int = floori(x)
	var iy: int = floori(y)
	var fx: float = x - float(ix)
	var fy: float = y - float(iy)
	var u: float = fx * fx * (3.0 - 2.0 * fx)
	var v: float = fy * fy * (3.0 - 2.0 * fy)
	var a: float = lerpf(lattice(ix, iy, seed_val), lattice(ix + 1, iy, seed_val), u)
	var b: float = lerpf(lattice(ix, iy + 1, seed_val), lattice(ix + 1, iy + 1, seed_val), u)
	return lerpf(a, b, v)
