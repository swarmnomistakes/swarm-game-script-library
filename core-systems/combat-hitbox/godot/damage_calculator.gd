# Swarm Game Script Library | Combat Damage and I-Frames (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use damage_calculator.gd alongside iframe_timer.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name DamageCalculator

enum DamageType { PHYSICAL, FIRE, ICE, TRUE_DAMAGE }

static func make_packet(amount: float, damage_type: int = DamageType.PHYSICAL, crit_mult: float = 1.0, source_id: String = "") -> Dictionary:
	return {"amount": amount, "type": damage_type, "crit_mult": crit_mult, "source_id": source_id}

static func compute(raw_damage: float, armor: float = 0.0, crit_mult: float = 1.0) -> float:
	var scaled: float = maxf(0.0, raw_damage) * maxf(1.0, crit_mult)
	var reduction: float = 100.0 / (100.0 + maxf(0.0, armor))
	return maxf(1.0, scaled * reduction) if raw_damage > 0.0 else 0.0

static func compute_packet(packet: Dictionary, armor: float = 0.0, resistances: Dictionary = {}) -> float:
	var raw: float = float(packet.get("amount", 0.0))
	if raw <= 0.0:
		return 0.0
	var dtype: int = int(packet.get("type", DamageType.PHYSICAL))
	var crit: float = float(packet.get("crit_mult", 1.0))
	if dtype == DamageType.TRUE_DAMAGE:
		return maxf(1.0, raw * maxf(1.0, crit))
	var base_dmg: float = compute(raw, armor if dtype == DamageType.PHYSICAL else 0.0, crit)
	var resist: float = clampf(float(resistances.get(dtype, 0.0)), -1.0, 0.9)
	return maxf(1.0, base_dmg * (1.0 - resist))
