# Swarm Game Script Library | Audio Step Sequencer (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use step_sequencer.gd alongside beat_pattern.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name StepSequencer

signal step_triggered(step_index: int)

var bpm: float = 120.0
var total_steps: int = 16
var current_step: int = 0
var _accum: float = 0.0

func step_duration() -> float:
	return 60.0 / maxf(1.0, bpm) / 4.0

func tick(delta: float) -> Array[int]:
	var fired: Array[int] = []
	_accum += delta
	var dur: float = step_duration()
	while _accum >= dur:
		_accum -= dur
		fired.append(current_step)
		step_triggered.emit(current_step)
		current_step = (current_step + 1) % maxi(1, total_steps)
	return fired
