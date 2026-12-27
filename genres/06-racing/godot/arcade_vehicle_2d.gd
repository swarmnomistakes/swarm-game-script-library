# Swarm Game Script Library | Arcade Vehicle Controller (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach arcade_vehicle_2d.gd to a CharacterBody2D with a CollisionShape2D.
#   2. Uses ui_up, ui_down, ui_left, ui_right for throttle, brake, and steering.

class_name SwarmArcadeVehicle2D
extends CharacterBody2D

@export var max_speed: float = 520.0
@export var acceleration: float = 420.0
@export var brake_force: float = 600.0
@export var drag: float = 160.0
@export var turn_rate: float = 3.2
@export var drift_grip: float = 6.0

var forward_speed: float = 0.0

func _physics_process(delta: float) -> void:
	var throttle: float = Input.get_axis("ui_down", "ui_up")
	var steer: float = Input.get_axis("ui_left", "ui_right")
	if throttle > 0.0:
		forward_speed = minf(max_speed, forward_speed + throttle * acceleration * delta)
	elif throttle < 0.0:
		forward_speed = maxf(-max_speed * 0.4, forward_speed + throttle * brake_force * delta)
	else:
		forward_speed = move_toward(forward_speed, 0.0, drag * delta)
	var speed_factor: float = clampf(absf(forward_speed) / maxf(1.0, max_speed * 0.35), 0.0, 1.0)
	rotation += steer * turn_rate * speed_factor * (1.0 if forward_speed >= 0.0 else -1.0) * delta
	velocity = velocity.lerp(Vector2.RIGHT.rotated(rotation) * forward_speed, clampf(drift_grip * delta, 0.0, 1.0))
	move_and_slide()
