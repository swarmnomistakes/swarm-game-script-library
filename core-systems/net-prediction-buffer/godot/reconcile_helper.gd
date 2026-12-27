# Swarm Game Script Library | Client Prediction Ring Buffer Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for prediction_buffer.gd.

extends RefCounted
class_name ReconcileHelper

static func needs_correction(predicted: Vector2, authoritative: Vector2, tol: float = 0.05) -> bool:
	return predicted.distance_to(authoritative) > tol
