# Swarm Game Script Library | Audio Mixer Bus and Ducking Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for mixer_ducking.gd.

extends RefCounted
class_name DbConverter

static func linear_to_db_safe(linear: float) -> float:
	return 20.0 * log(maxf(linear, 0.0001)) / log(10.0)

static func db_to_linear_safe(db: float) -> float:
	return pow(10.0, db / 20.0)
