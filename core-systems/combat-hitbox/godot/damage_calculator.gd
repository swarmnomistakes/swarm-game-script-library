# Swarm Game Script Library | Combat Damage and I-Frames (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use damage_calculator.gd alongside iframe_timer.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name DamageCalculator

static func compute(raw_damage: float, armor: float = 0.0, crit_mult: float = 1.0) -> float:
	var scaled: float = maxf(0.0, raw_damage) * maxf(1.0, crit_mult)
	var reduction: float = 100.0 / (100.0 + maxf(0.0, armor))
	return maxf(1.0, scaled * reduction) if raw_damage > 0.0 else 0.0
