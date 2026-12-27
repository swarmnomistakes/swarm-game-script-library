# Swarm Game Script Library | Offline Progress and Prestige Calculator (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach offline_prestige.gd to your economy manager Node.
#   2. Call compute_offline_gain() on load and compute_prestige_points() before reset.

class_name SwarmOfflinePrestige
extends Node

@export var max_offline_seconds: float = 28800.0
@export var offline_efficiency: float = 0.75
@export var prestige_threshold: float = 10000.0
@export var bonus_per_point: float = 0.1

func compute_offline_gain(last_unix: int, now_unix: int, income_per_sec: float) -> float:
	return clampf(float(now_unix - last_unix), 0.0, max_offline_seconds) * maxf(0.0, income_per_sec) * clampf(offline_efficiency, 0.0, 1.0)

func compute_prestige_points(lifetime_earned: float) -> int:
	return 0 if lifetime_earned < prestige_threshold else int(floor(sqrt(lifetime_earned / prestige_threshold)))

func multiplier_for_points(total_points: int) -> float:
	return 1.0 + float(maxi(0, total_points)) * bonus_per_point
