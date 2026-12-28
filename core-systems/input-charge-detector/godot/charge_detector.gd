# Swarm Game Script Library | Directional Charge Detector (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Pass normalized stick or d-pad axes into update(x, y, dt) and check consume_charge_release(direction) for eight-way charge moves. A brief neutral input preserves an unfinished charge within the configured grace window.
#   2. Zero external dependencies and zero network calls.

class_name ChargeDetector
extends RefCounted

var required_hold: float = 0.55
var release_window: float = 0.2
var threshold: float = 0.35
var neutral_grace: float = 0.08
var _hold_dir: String = "neutral"
var _hold_time: float = 0.0
var _neutral_elapsed: float = 0.0
var _ready: Dictionary = {}

func update(x: float, y: float, dt: float) -> String:
	var d: float = maxf(0.0, dt)
	for k in _ready.keys().duplicate():
		_ready[k] = float(_ready[k]) - d
		if float(_ready[k]) <= 0.0:
			_ready.erase(k)
	var cur: String = DirectionQuantizer.to_sector_8(x, y, threshold)
	if cur == "neutral":
		if _hold_dir != "neutral":
			if _hold_time >= required_hold:
				_ready[_hold_dir] = release_window
				_hold_dir = "neutral"
				_hold_time = 0.0
				_neutral_elapsed = 0.0
			else:
				_neutral_elapsed += d
				if _neutral_elapsed > neutral_grace:
					_hold_dir = "neutral"
					_hold_time = 0.0
					_neutral_elapsed = 0.0
	elif cur == _hold_dir:
		_neutral_elapsed = 0.0
		_hold_time += d
	else:
		if _hold_dir != "neutral" and _hold_time >= required_hold:
			_ready[_hold_dir] = release_window
		_hold_dir = cur
		_hold_time = d
		_neutral_elapsed = 0.0
	return cur

func consume_charge_release(direction: String) -> bool:
	if _ready.has(direction) and float(_ready[direction]) > 0.0:
		_ready.erase(direction)
		return true
	return false
