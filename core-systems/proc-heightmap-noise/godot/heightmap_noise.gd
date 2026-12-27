# Swarm Game Script Library | Seeded Heightmap Noise (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use heightmap_noise.gd alongside value_hash.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name HeightmapNoise

static func fbm(x: float, y: float, octaves: int = 4, seed_val: int = 1) -> float:
	var total: float = 0.0
	var amp: float = 0.5
	var freq: float = 1.0
	var norm: float = 0.0
	for _i in range(octaves):
		total += ValueHash.sample_2d(x * freq, y * freq, seed_val) * amp
		norm += amp
		amp *= 0.5
		freq *= 2.0
	return total / maxf(0.0001, norm)
