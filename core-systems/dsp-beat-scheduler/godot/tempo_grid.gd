# Swarm Game Script Library | Beat Grid Scheduler Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register step events with schedule(tick, label) and call poll(current_time, lookahead) each frame or audio block. Swing continuously remaps time within each beat while preserving whole-beat times.
#   2. Zero external dependencies and zero network calls.

class_name TempoGrid
extends RefCounted

var bpm: float = 120.0
var ppq: int = 96
var beats_per_bar: int = 4
var swing: float = 0.0

func seconds_per_tick() -> float:
	return (60.0 / maxf(20.0, bpm)) / float(maxi(1, ppq))

func tick_to_seconds(tick: int) -> float:
	var t: float = float(tick)
	var beat_sec: float = 60.0 / maxf(20.0, bpm)
	var p: float = float(maxi(1, ppq))
	var beat_idx: float = floor(t / p)
	var frac: float = (t - beat_idx * p) / p
	var sw: float = clampf(swing, 0.0, 0.5)
	var swung_frac: float = frac
	if sw > 0.0:
		swung_frac = frac * (1.0 + sw) if frac <= 0.5 else 0.5 * (1.0 + sw) + (frac - 0.5) * (1.0 - sw)
	return (beat_idx + swung_frac) * beat_sec
