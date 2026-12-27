# Swarm Game Script Library | RTS Unit Selection and Commands (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach rts_unit_selection.gd to a Node2D and place selectable units in the 'rts_units' group.
#   2. Left click drag selects units; right click issues set_move_target(world_pos) commands.

class_name SwarmRtsSelection
extends Node2D

signal selection_changed(selected_units: Array)
signal move_command_issued(units: Array, destination: Vector2)

@export var unit_group: StringName = &"rts_units"

var selected_units: Array[Node2D] = []
var _dragging: bool = false
var _drag_start: Vector2 = Vector2.ZERO
var _drag_end: Vector2 = Vector2.ZERO

func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventMouseButton:
		var mb := event as InputEventMouseButton
		if mb.button_index == MOUSE_BUTTON_LEFT:
			if mb.pressed:
				_dragging = true
				_drag_start = get_global_mouse_position()
				_drag_end = _drag_start
			elif _dragging:
				_dragging = false
				_drag_end = get_global_mouse_position()
				select_in_rect(_make_rect(_drag_start, _drag_end))
		elif mb.button_index == MOUSE_BUTTON_RIGHT and mb.pressed and not selected_units.is_empty():
			var dest: Vector2 = get_global_mouse_position()
			for unit in selected_units:
				if is_instance_valid(unit) and unit.has_method("set_move_target"):
					unit.call("set_move_target", dest)
			move_command_issued.emit(selected_units, dest)
	elif event is InputEventMouseMotion and _dragging:
		_drag_end = get_global_mouse_position()

func _make_rect(a: Vector2, b: Vector2) -> Rect2:
	return Rect2(Vector2(minf(a.x, b.x), minf(a.y, b.y)), Vector2(absf(a.x - b.x), absf(a.y - b.y)).max(Vector2(16.0, 16.0)))

func select_in_rect(box: Rect2) -> void:
	selected_units.clear()
	for node in get_tree().get_nodes_in_group(unit_group):
		var unit := node as Node2D
		if unit != null and box.has_point(unit.global_position):
			selected_units.append(unit)
	selection_changed.emit(selected_units)
