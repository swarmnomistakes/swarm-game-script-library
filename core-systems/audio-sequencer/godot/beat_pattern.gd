# Swarm Game Script Library | Audio Step Sequencer Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for step_sequencer.gd.

extends RefCounted
class_name BeatPattern

var hits: PackedByteArray = PackedByteArray()
var velocities: PackedFloat32Array = PackedFloat32Array()

func configure(length: int) -> void:
	var n: int = maxi(1, length)
	hits.resize(n)
	hits.fill(0)
	velocities.resize(n)
	velocities.fill(0.0)

func toggle(index: int, velocity: float = 1.0) -> void:
	if index >= 0 and index < hits.size():
		if hits[index] != 0:
			hits[index] = 0
			velocities[index] = 0.0
		else:
			set_velocity(index, velocity)

func set_velocity(index: int, velocity: float) -> void:
	if index >= 0 and index < velocities.size():
		var clamped: float = clampf(velocity, 0.0, 1.0)
		velocities[index] = clamped
		hits[index] = 1 if clamped > 0.0 else 0

func get_velocity(index: int) -> float:
	return velocities[index] if index >= 0 and index < velocities.size() else 0.0

func is_active(index: int) -> bool:
	return index >= 0 and index < hits.size() and hits[index] != 0
