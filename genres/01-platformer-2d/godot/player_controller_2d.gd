# Swarm Game Script Library | 2D Platformer Player Controller (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Create a CharacterBody2D node, add a CollisionShape2D child, attach this script.
#   2. Make sure the Input Map has ui_left, ui_right and ui_accept (they exist by default).
#   3. Optional: add a child node that implements play_sfx(name: String) and assign it to sfx_player.
extends CharacterBody2D

signal jumped
signal landed

@export var move_speed: float = 260.0
@export var acceleration: float = 1800.0
@export var friction: float = 2200.0
@export var jump_velocity: float = -520.0
@export var gravity: float = 1400.0
@export var fall_gravity_multiplier: float = 1.4
@export var max_fall_speed: float = 1100.0
@export var coyote_time: float = 0.10
@export var jump_buffer_time: float = 0.12
@export var jump_cut_multiplier: float = 0.45
@export var sfx_player: Node

var _coyote_timer: float = 0.0
var _jump_buffer_timer: float = 0.0
var _was_on_floor: bool = false


func _physics_process(delta: float) -> void:
	var on_floor := is_on_floor()

	# Coyote time keeps a jump possible shortly after walking off a ledge.
	if on_floor:
		_coyote_timer = coyote_time
	else:
		_coyote_timer = maxf(_coyote_timer - delta, 0.0)

	# Jump buffering remembers a jump press made just before landing.
	if Input.is_action_just_pressed("ui_accept"):
		_jump_buffer_timer = jump_buffer_time
	else:
		_jump_buffer_timer = maxf(_jump_buffer_timer - delta, 0.0)

	_apply_gravity(delta, on_floor)
	_apply_horizontal(delta)
	_try_jump()
	_try_jump_cut()

	move_and_slide()

	var now_on_floor := is_on_floor()
	if now_on_floor and not _was_on_floor:
		landed.emit()
		_play_sfx("land")
	_was_on_floor = now_on_floor


func _apply_gravity(delta: float, on_floor: bool) -> void:
	if on_floor:
		return
	var g := gravity
	if velocity.y > 0.0:
		g *= fall_gravity_multiplier
	velocity.y = minf(velocity.y + g * delta, max_fall_speed)


func _apply_horizontal(delta: float) -> void:
	var direction := Input.get_axis("ui_left", "ui_right")
	if direction != 0.0:
		velocity.x = move_toward(velocity.x, direction * move_speed, acceleration * delta)
	else:
		velocity.x = move_toward(velocity.x, 0.0, friction * delta)


func _try_jump() -> void:
	if _jump_buffer_timer > 0.0 and _coyote_timer > 0.0:
		velocity.y = jump_velocity
		_jump_buffer_timer = 0.0
		_coyote_timer = 0.0
		jumped.emit()
		_play_sfx("jump")


func _try_jump_cut() -> void:
	# Releasing jump early cuts the rise for variable jump height.
	if Input.is_action_just_released("ui_accept") and velocity.y < 0.0:
		velocity.y *= jump_cut_multiplier


func _play_sfx(sfx_name: String) -> void:
	if sfx_player != null and sfx_player.has_method("play_sfx"):
		sfx_player.call("play_sfx", sfx_name)
