# Swarm Game Script Library | Seeded Heightmap Noise Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for heightmap_noise.py.

def classify_biome(elevation):
    if elevation < 0.35:
        return "water"
    if elevation < 0.45:
        return "sand"
    if elevation < 0.72:
        return "grass"
    return "mountain"
