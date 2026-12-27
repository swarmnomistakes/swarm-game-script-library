# Swarm Game Script Library | HUD and Pause Controller (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach hud_controller.gd to a CanvasLayer with optional ProgressBar, Label, and PausePanel nodes.
#   2. Assign node paths in the Inspector and call set_health(), add_score(), or show_toast().

class_name SwarmHudController
extends CanvasLayer

signal pause_toggled(is_paused: bool)

@export var health_bar_path: NodePath
@export var score_label_path: NodePath
@export var toast_label_path: NodePath
@export var pause_panel_path: NodePath
@export var pause_action: StringName = &"ui_cancel"

var score: int = 0
var max_health: float = 100.0
var current_health: float = 100.0
var _toast_timer: float = 0.0

func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	_refresh_hud()
	var panel: Control = get_node_or_null(pause_panel_path) as Control
	if panel != null:
		panel.visible = false

func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed(pause_action):
		toggle_pause()

func _process(delta: float) -> void:
	if _toast_timer > 0.0:
		_toast_timer -= delta
		if _toast_timer <= 0.0:
			var toast: Label = get_node_or_null(toast_label_path) as Label
			if toast != null:
				toast.visible = false

func set_health(current_val: float, max_val: float = -1.0) -> void:
	if max_val > 0.0:
		max_health = max_val
	current_health = clampf(current_val, 0.0, max_health)
	_refresh_hud()

func add_score(delta_points: int) -> void:
	score = maxi(0, score + delta_points)
	_refresh_hud()

func show_toast(message: String, duration: float = 2.0) -> void:
	var toast: Label = get_node_or_null(toast_label_path) as Label
	if toast != null:
		toast.text = message
		toast.visible = true
	_toast_timer = maxf(0.1, duration)

func toggle_pause() -> void:
	var next_paused: bool = not get_tree().paused
	get_tree().paused = next_paused
	var panel: Control = get_node_or_null(pause_panel_path) as Control
	if panel != null:
		panel.visible = next_paused
	pause_toggled.emit(next_paused)

func _refresh_hud() -> void:
	var bar: Range = get_node_or_null(health_bar_path) as Range
	if bar != null:
		bar.max_value = max_health
		bar.value = current_health
	var lbl: Label = get_node_or_null(score_label_path) as Label
	if lbl != null:
		lbl.text = "Score: %d" % score
