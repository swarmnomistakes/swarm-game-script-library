# Swarm Game Script Library | Top Down RPG Player Controller (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach top_down_rpg_controller.gd to a CharacterBody2D with a CollisionShape2D.
#   2. Uses ui_left, ui_right, ui_up, ui_down for movement and ui_accept for interaction.

class_name SwarmTopDownRpgController
extends CharacterBody2D

signal interacted(target: Object)

@export var move_speed: float = 180.0
@export var acceleration: float = 1200.0
@export var interact_distance: float = 36.0

var facing_dir: Vector2 = Vector2.DOWN

func _physics_process(delta: float) -> void:
	var input_vec: Vector2 = Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	if input_vec.length() > 0.05:
		facing_dir = input_vec.normalized()
	velocity = velocity.move_toward(input_vec * move_speed, acceleration * delta)
	move_and_slide()
	if Input.is_action_just_pressed("ui_accept"):
		try_interact()

func try_interact() -> Object:
	var query := PhysicsRayQueryParameters2D.create(global_position, global_position + facing_dir * interact_distance)
	query.exclude = [get_rid()]
	var target: Object = get_world_2d().direct_space_state.intersect_ray(query).get("collider", null)
	if target != null:
		if target.has_method("on_interact"):
			target.call("on_interact", self)
		interacted.emit(target)
	return target
