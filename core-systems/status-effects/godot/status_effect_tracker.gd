# Swarm Game Script Library | Status Effect Stacker (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use status_effect_tracker.gd alongside effect_definition.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name StatusEffectTracker

signal effect_ticked(effect_id: String, amount: float, stacks: int)

var _active: Dictionary = {}
var _defs: Dictionary = {}

func register_definition(defn: EffectDefinition) -> void:
	if defn != null and defn.id != "":
		_defs[defn.id] = defn

func apply(effect_id: String, duration: float, stacks: int = 1, max_stacks: int = 5, defn: EffectDefinition = null, on_tick: Callable = Callable()) -> void:
	if defn != null:
		_defs[effect_id] = defn
	var resolved_def: EffectDefinition = _defs.get(effect_id, null)
	var cap: int = resolved_def.max_stacks if resolved_def != null else max_stacks
	var interval: float = resolved_def.tick_interval if resolved_def != null else 0.0
	var per_tick: float = resolved_def.value_per_tick if resolved_def != null else 0.0
	if not _active.has(effect_id):
		_active[effect_id] = {
			"time": duration,
			"stacks": mini(stacks, cap),
			"tick_interval": interval,
			"value_per_tick": per_tick,
			"tick_accum": 0.0,
			"on_tick": on_tick,
		}
	else:
		var e: Dictionary = _active[effect_id]
		e["time"] = maxf(float(e["time"]), duration)
		e["stacks"] = mini(int(e["stacks"]) + stacks, cap)
		if on_tick.is_valid():
			e["on_tick"] = on_tick

func tick(delta: float, on_tick: Callable = Callable()) -> Array[Dictionary]:
	var events: Array[Dictionary] = []
	for k in _active.keys().duplicate():
		var e: Dictionary = _active[k]
		var interval: float = float(e["tick_interval"])
		var effective_dt: float = minf(delta, maxf(0.0, float(e["time"])))
		if interval > 0.0:
			e["tick_accum"] = float(e["tick_accum"]) + effective_dt
			while float(e["tick_accum"]) >= interval:
				e["tick_accum"] = float(e["tick_accum"]) - interval
				var amount: float = float(e["value_per_tick"]) * float(e["stacks"])
				var ev: Dictionary = {"effect_id": str(k), "amount": amount, "stacks": int(e["stacks"])}
				events.append(ev)
				effect_ticked.emit(str(k), amount, int(e["stacks"]))
				var cb: Callable = e["on_tick"]
				if cb.is_valid():
					cb.call(str(k), amount, int(e["stacks"]))
				if on_tick.is_valid():
					on_tick.call(str(k), amount, int(e["stacks"]))
		e["time"] = float(e["time"]) - delta
		if float(e["time"]) <= 0.0:
			_active.erase(k)
	return events

func get_stacks(effect_id: String) -> int:
	return int(_active[effect_id]["stacks"]) if _active.has(effect_id) else 0
