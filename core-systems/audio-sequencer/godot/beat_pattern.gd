# Swarm Game Script Library | Audio Step Sequencer Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for step_sequencer.gd.

extends RefCounted
class_name BeatPattern

var hits: PackedByteArray = PackedByteArray()

func configure(length: int) -> void:
	hits.resize(maxi(1, length))
	hits.fill(0)

func toggle(index: int) -> void:
	if index >= 0 and index < hits.size():
		hits[index] = 0 if hits[index] != 0 else 1

func is_active(index: int) -> bool:
	return index >= 0 and index < hits.size() and hits[index] != 0
