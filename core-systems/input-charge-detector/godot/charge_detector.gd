# Swarm Game Script Library | Directional Charge Detector (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Pass normalized stick or d-pad axes into update(x, y, dt) and check consume_charge_release(direction) for specials.
#   2. Zero external dependencies and zero network calls.

class_name ChargeDetector
extends RefCounted

var required_hold: float = 0.55
var release_window: float = 0.2
var threshold: float = 0.35
var _hold_dir: String = "neutral"
var _hold_time: float = 0.0
var _ready: Dictionary = {}

func update(x: float, y: float, dt: float) -> void:
	var d: float = maxf(0.0, dt)
	var cur: String = DirectionQuantizer.to_cardinal(x, y, threshold)
	if cur == _hold_dir and cur != "neutral":
		_hold_time += d
	else:
		if _hold_time >= required_hold and _hold_dir != "neutral":
			_ready[_hold_dir] = release_window
		_hold_dir = cur
		_hold_time = d if cur != "neutral" else 0.0
	var expired: Array[String] = []
	for k in _ready.keys():
		_ready[k] = float(_ready[k]) - d
		if float(_ready[k]) <= 0.0:
			expired.append(str(k))
	for k in expired:
		_ready.erase(k)

func consume_charge_release(direction: String) -> bool:
	if _ready.has(direction):
		_ready.erase(direction)
		return true
	return false
