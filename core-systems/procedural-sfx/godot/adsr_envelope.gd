# Swarm Game Script Library | Procedural SFX Envelope and Osc (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use adsr_envelope.gd alongside oscillator_math.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name AdsrEnvelope

static func evaluate(t: float, duration: float, attack: float = 0.01, decay: float = 0.08, sustain: float = 0.6, release: float = 0.1) -> float:
	if t < 0.0 or t > duration + release:
		return 0.0
	if t < attack:
		return t / maxf(attack, 0.0001)
	if t < attack + decay:
		var k: float = (t - attack) / maxf(decay, 0.0001)
		return lerpf(1.0, sustain, k)
	if t <= duration:
		return sustain
	var rk: float = (t - duration) / maxf(release, 0.0001)
	return lerpf(sustain, 0.0, rk)
