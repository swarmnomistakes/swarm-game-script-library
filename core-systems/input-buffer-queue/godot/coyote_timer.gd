# Swarm Game Script Library | Coyote and Input Buffer Queue Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Call push(action) on press, update(dt, grounded) each tick, and consume(action) when your state allows execution.
#   2. Zero external dependencies and zero network calls.

class_name CoyoteTimer
extends RefCounted

var duration: float = 0.12
var remaining: float = 0.0

func _init(p_duration: float = 0.12) -> void:
	duration = maxf(0.0, p_duration)

func update(dt: float, grounded: bool) -> void:
	if grounded:
		remaining = duration
	else:
		remaining = maxf(0.0, remaining - maxf(0.0, dt))

func is_active() -> bool:
	return remaining > 0.0

func consume() -> bool:
	if remaining > 0.0:
		remaining = 0.0
		return true
	return false
