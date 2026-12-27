# Swarm Game Script Library | Beat Grid Scheduler Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register step events by tick offset and call poll(current_time, lookahead) each frame or audio block.
#   2. Zero external dependencies and zero network calls.

class_name TempoGrid
extends RefCounted

var bpm: float = 120.0
var ppq: int = 96
var beats_per_bar: int = 4
var swing: float = 0.0

func seconds_per_tick() -> float:
	return (60.0 / maxf(20.0, bpm)) / float(max(1, ppq))

func tick_to_seconds(tick: int) -> float:
	var base: float = float(tick) * seconds_per_tick()
	var half_beat: float = float(ppq) * 0.5
	if swing > 0.0 and absf(fmod(float(tick), float(ppq)) - half_beat) < 0.001:
		base += swing * half_beat * seconds_per_tick()
	return base
