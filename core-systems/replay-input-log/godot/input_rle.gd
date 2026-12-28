# Swarm Game Script Library | Replay Input Logger Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for input_recorder.gd.

extends RefCounted
class_name InputRle

static func encode(frames: Array[int]) -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	if frames.is_empty():
		return out
	var cur: int = frames[0]
	var run: int = 1
	for i in range(1, frames.size()):
		if frames[i] == cur:
			run += 1
		else:
			out.append({"m": cur, "n": run})
			cur = frames[i]
			run = 1
	out.append({"m": cur, "n": run})
	return out

static func decode(runs: Array[Dictionary]) -> Array[int]:
	var out: Array[int] = []
	for item in runs:
		var m: int = int(item.get("m", 0))
		var n: int = int(item.get("n", 0))
		for _i in range(maxi(0, n)):
			out.append(m)
	return out
