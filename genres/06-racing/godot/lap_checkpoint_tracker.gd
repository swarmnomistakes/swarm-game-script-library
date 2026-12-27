# Swarm Game Script Library | Lap and Checkpoint Tracker (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach lap_checkpoint_tracker.gd to your race manager Node.
#   2. Call pass_checkpoint(index) when the vehicle enters each checkpoint trigger.

class_name SwarmLapTracker
extends Node

signal lap_completed(lap_number: int, lap_time: float)
signal race_finished(total_time: float, best_lap: float)

@export var total_checkpoints: int = 4
@export var total_laps: int = 3

var current_lap: int = 1
var next_checkpoint: int = 0
var race_elapsed: float = 0.0
var lap_elapsed: float = 0.0
var best_lap_time: float = INF
var finished: bool = false

func _process(delta: float) -> void:
	if finished:
		return
	race_elapsed += delta
	lap_elapsed += delta

func pass_checkpoint(index: int) -> bool:
	if finished or index != next_checkpoint:
		return false
	next_checkpoint += 1
	if next_checkpoint >= total_checkpoints:
		next_checkpoint = 0
		best_lap_time = minf(best_lap_time, lap_elapsed)
		lap_completed.emit(current_lap, lap_elapsed)
		lap_elapsed = 0.0
		if current_lap >= total_laps:
			finished = true
			race_finished.emit(race_elapsed, best_lap_time)
		else:
			current_lap += 1
	return true
