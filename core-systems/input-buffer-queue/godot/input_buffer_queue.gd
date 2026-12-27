# Swarm Game Script Library | Coyote and Input Buffer Queue (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Call push(action) on press, update(dt, grounded) each tick, and consume(action) when your state allows execution.
#   2. Zero external dependencies and zero network calls.

class_name InputBufferQueue
extends RefCounted

var buffer_window: float = 0.15
var coyote: CoyoteTimer = CoyoteTimer.new(0.12)
var _buffered: Dictionary = {}

func push(action: String) -> void:
	_buffered[action] = buffer_window

func update(dt: float, grounded: bool) -> void:
	coyote.update(dt, grounded)
	var expired: Array[String] = []
	for k in _buffered.keys():
		_buffered[k] = float(_buffered[k]) - maxf(0.0, dt)
		if float(_buffered[k]) <= 0.0:
			expired.append(str(k))
	for k in expired:
		_buffered.erase(k)

func consume(action: String) -> bool:
	if _buffered.has(action):
		_buffered.erase(action)
		return true
	return false

func try_coyote_jump(action: String = "jump") -> bool:
	if coyote.is_active() and consume(action):
		coyote.consume()
		return true
	return false
