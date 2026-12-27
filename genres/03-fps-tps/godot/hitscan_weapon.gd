# Swarm Game Script Library | Hitscan Weapon System (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach hitscan_weapon.gd as a child of your Camera3D or weapon pivot.
#   2. Call try_fire(origin, forward) and start_reload() from your input handler.

class_name SwarmHitscanWeapon
extends Node3D

signal fired(hit_position: Vector3, collider: Object)
signal ammo_changed(current_ammo: int, mag_size: int)
signal reload_finished(current_ammo: int)

@export var damage: float = 25.0
@export var max_range: float = 120.0
@export var fire_rate_sec: float = 0.14
@export var mag_size: int = 30
@export var reload_duration: float = 1.4

var current_ammo: int = 30
var _cooldown: float = 0.0
var _reload_timer: float = 0.0

func _ready() -> void:
	current_ammo = mag_size

func _process(delta: float) -> void:
	if _cooldown > 0.0:
		_cooldown = maxf(0.0, _cooldown - delta)
	if _reload_timer > 0.0:
		_reload_timer -= delta
		if _reload_timer <= 0.0:
			current_ammo = mag_size
			ammo_changed.emit(current_ammo, mag_size)
			reload_finished.emit(current_ammo)

func can_fire() -> bool:
	return _cooldown <= 0.0 and _reload_timer <= 0.0 and current_ammo > 0

func start_reload() -> void:
	if _reload_timer > 0.0 or current_ammo >= mag_size:
		return
	_reload_timer = reload_duration

func try_fire(origin: Vector3, direction: Vector3) -> Dictionary:
	if not can_fire():
		return {}
	current_ammo -= 1
	_cooldown = fire_rate_sec
	ammo_changed.emit(current_ammo, mag_size)
	var query := PhysicsRayQueryParameters3D.create(origin, origin + direction.normalized() * max_range)
	var hit: Dictionary = get_world_3d().direct_space_state.intersect_ray(query)
	var hit_pos: Vector3 = hit.get("position", origin + direction.normalized() * max_range)
	var collider: Object = hit.get("collider", null)
	if collider != null and collider.has_method("apply_damage"):
		collider.call("apply_damage", damage)
	fired.emit(hit_pos, collider)
	return hit
