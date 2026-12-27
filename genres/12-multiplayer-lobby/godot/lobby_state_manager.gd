# Swarm Game Script Library | Multiplayer Lobby State Manager (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach lobby_state_manager.gd to a Node; wire your ENet or WebSocket transport to its methods.
#   2. Call create_lobby(), join_player(), set_ready(), and can_start_match().

class_name SwarmLobbyStateManager
extends Node

signal lobby_updated(snapshot: Dictionary)
signal match_ready(room_code: String)

@export var max_players: int = 4

var room_code: String = ""
var host_peer_id: int = -1
var players: Dictionary = {}

func create_lobby(host_id: int, host_name: String, code: String = "SWARM1") -> Dictionary:
	room_code = code.to_upper()
	host_peer_id = host_id
	players.clear()
	join_player(host_id, host_name)
	return get_snapshot()

func join_player(peer_id: int, display_name: String) -> bool:
	if players.size() >= max_players and not players.has(peer_id):
		return false
	players[peer_id] = {"peer_id": peer_id, "name": display_name, "ready": false}
	lobby_updated.emit(get_snapshot())
	return true

func leave_player(peer_id: int) -> void:
	players.erase(peer_id)
	if peer_id == host_peer_id:
		host_peer_id = int(players.keys()[0]) if not players.is_empty() else -1
	lobby_updated.emit(get_snapshot())

func set_ready(peer_id: int, is_ready: bool) -> bool:
	if not players.has(peer_id):
		return false
	players[peer_id]["ready"] = is_ready
	lobby_updated.emit(get_snapshot())
	if can_start_match():
		match_ready.emit(room_code)
	return true

func can_start_match() -> bool:
	if players.size() < 2:
		return false
	for p in players.values():
		if not bool(p["ready"]):
			return false
	return true

func get_snapshot() -> Dictionary:
	return {"room_code": room_code, "host_peer_id": host_peer_id, "players": players.duplicate(true)}
