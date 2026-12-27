# Swarm Game Script Library | Pooled Audio Manager (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Add audio_manager.gd as an Autoload singleton.
#   2. Call play_sfx(stream), play_music(stream), and set_bus_volume('Master', 0.8).

class_name SwarmAudioManager
extends Node

@export var sfx_pool_size: int = 8
@export var sfx_bus: StringName = &"SFX"
@export var music_bus: StringName = &"Music"

var _sfx_players: Array[AudioStreamPlayer] = []
var _sfx_index: int = 0
var _music_player: AudioStreamPlayer

func _ready() -> void:
	_music_player = AudioStreamPlayer.new()
	_music_player.bus = _safe_bus(music_bus)
	add_child(_music_player)
	for i in range(maxi(1, sfx_pool_size)):
		var player := AudioStreamPlayer.new()
		player.bus = _safe_bus(sfx_bus)
		add_child(player)
		_sfx_players.append(player)

func _safe_bus(bus_name: StringName) -> StringName:
	return bus_name if AudioServer.get_bus_index(bus_name) >= 0 else &"Master"

func play_sfx(stream: AudioStream, volume_db: float = 0.0, pitch_jitter: float = 0.05) -> void:
	if stream == null or _sfx_players.is_empty():
		return
	var player: AudioStreamPlayer = _sfx_players[_sfx_index]
	_sfx_index = (_sfx_index + 1) % _sfx_players.size()
	player.stream = stream
	player.volume_db = volume_db
	player.pitch_scale = 1.0 + randf_range(-pitch_jitter, pitch_jitter)
	player.play()

func play_music(stream: AudioStream, volume_db: float = -4.0) -> void:
	if stream == null or (_music_player.stream == stream and _music_player.playing):
		return
	_music_player.stream = stream
	_music_player.volume_db = volume_db
	_music_player.play()

func stop_music() -> void:
	_music_player.stop()

func set_bus_volume(bus_name: StringName, linear_value: float) -> void:
	var idx: int = AudioServer.get_bus_index(bus_name)
	if idx < 0:
		return
	AudioServer.set_bus_volume_db(idx, linear_to_db(clampf(linear_value, 0.0001, 1.0)))
	AudioServer.set_bus_mute(idx, linear_value <= 0.0001)
