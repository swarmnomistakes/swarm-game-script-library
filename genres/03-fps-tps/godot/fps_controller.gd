# Swarm Game Script Library | First Person Controller (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach fps_controller.gd to a CharacterBody3D with a Node3D head pivot child.
#   2. Assign head_pivot_path in Inspector; uses ui_left, ui_right, ui_up, ui_down, ui_accept.

class_name SwarmFpsController
extends CharacterBody3D

@export var move_speed: float = 6.5
@export var sprint_speed: float = 9.5
@export var jump_velocity: float = 5.2
@export var gravity: float = 14.0
@export var mouse_sensitivity: float = 0.0022
@export var head_pivot_path: NodePath

var _pitch: float = 0.0
var _head_pivot: Node3D = null

func _ready() -> void:
	_head_pivot = get_node_or_null(head_pivot_path) as Node3D

func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventMouseMotion and Input.get_mouse_mode() == Input.MOUSE_MODE_CAPTURED:
		rotate_y(-event.relative.x * mouse_sensitivity)
		_pitch = clampf(_pitch - event.relative.y * mouse_sensitivity, -1.45, 1.45)
		if _head_pivot != null:
			_head_pivot.rotation.x = _pitch

func _physics_process(delta: float) -> void:
	if not is_on_floor():
		velocity.y -= gravity * delta
	elif Input.is_action_just_pressed("ui_accept"):
		velocity.y = jump_velocity
	var input_vec: Vector2 = Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	var wish_dir: Vector3 = (transform.basis * Vector3(input_vec.x, 0.0, input_vec.y)).normalized()
	var speed: float = sprint_speed if Input.is_key_pressed(KEY_SHIFT) else move_speed
	velocity.x = move_toward(velocity.x, wish_dir.x * speed, 40.0 * delta)
	velocity.z = move_toward(velocity.z, wish_dir.z * speed, 40.0 * delta)
	move_and_slide()
