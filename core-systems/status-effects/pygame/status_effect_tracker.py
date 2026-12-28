# Swarm Game Script Library | Status Effect Stacker (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use status_effect_tracker.py alongside effect_definition.py in your pygame project.
# 2. Run headless check: python3 status_effect_tracker.py --smoke-test

import sys


class StatusEffectTracker:
    def __init__(self):
        self._active = {}
        self._defs = {}

    def register_definition(self, definition):
        if definition is not None and getattr(definition, "effect_id", ""):
            self._defs[definition.effect_id] = definition

    def apply(self, effect_id, duration, add_stacks=1, max_stacks=5, definition=None, on_tick=None):
        if definition is not None:
            self._defs[effect_id] = definition
        defn = self._defs.get(effect_id)
        cap = defn.max_stacks if defn is not None else max_stacks
        tick_interval = defn.tick_interval if defn is not None else 0.0
        value_per_tick = defn.value_per_tick if defn is not None else 0.0
        if effect_id not in self._active:
            self._active[effect_id] = {
                "time": float(duration),
                "stacks": min(add_stacks, cap),
                "tick_interval": float(tick_interval),
                "value_per_tick": float(value_per_tick),
                "tick_accum": 0.0,
                "on_tick": on_tick,
            }
        else:
            e = self._active[effect_id]
            e["time"] = max(e["time"], float(duration))
            e["stacks"] = min(cap, e["stacks"] + add_stacks)
            if on_tick is not None:
                e["on_tick"] = on_tick

    def tick(self, dt, on_tick=None):
        events = []
        for k in list(self._active.keys()):
            e = self._active[k]
            eff_dt = min(float(dt), max(0.0, e["time"]))
            interval = e["tick_interval"]
            if interval > 0.0:
                e["tick_accum"] += eff_dt
                while e["tick_accum"] + 1e-9 >= interval:
                    e["tick_accum"] -= interval
                    amount = e["value_per_tick"] * e["stacks"]
                    ev = {"effect_id": k, "amount": amount, "stacks": e["stacks"]}
                    events.append(ev)
                    if callable(e["on_tick"]):
                        e["on_tick"](ev)
                    if callable(on_tick):
                        on_tick(ev)
            e["time"] -= float(dt)
            if e["time"] <= 0.0:
                del self._active[k]
        return events

    def get_stacks(self, effect_id):
        return self._active.get(effect_id, {}).get("stacks", 0)


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    from effect_definition import EffectDefinition
    t = StatusEffectTracker()
    seen = []
    t.register_definition(EffectDefinition("poison", max_stacks=3, tick_interval=0.5, value_per_tick=4.0))
    t.apply("poison", 1.2, 2)
    evs = t.tick(1.0, on_tick=seen.append)
    assert len(evs) == 2 and len(seen) == 2 and evs[0]["amount"] == 8.0
    t.tick(0.5)
    assert t.get_stacks("poison") == 0
    print("status_effect_tracker smoke test ok")
