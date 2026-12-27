# Swarm Game Script Library | Fixed Tick Network Clock (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use tick_clock.gd alongside tick_smoother.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name TickClock

var tick_rate: float = 60.0
var fixed_dt: float = 1.0 / 60.0
var accumulator: float = 0.0
var tick_index: int = 0

func _init(rate_hz: float = 60.0) -> void:
	tick_rate = maxf(1.0, rate_hz)
	fixed_dt = 1.0 / tick_rate

func advance(delta: float, max_steps: int = 8) -> int:
	accumulator += maxf(0.0, delta)
	var steps: int = 0
	while accumulator >= fixed_dt and steps < max_steps:
		accumulator -= fixed_dt
		tick_index += 1
		steps += 1
	return steps
