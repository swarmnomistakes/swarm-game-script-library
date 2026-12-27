# Swarm Game Script Library | Multiplayer Lobby State Manager (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import LobbyStateManager in your Pygame lobby screen.
#   2. Headless check: python lobby_state_manager.py --smoke-test.

import argparse
from dataclasses import dataclass
from typing import Dict, Optional


@dataclass
class LobbyPlayer:
    peer_id: int
    name: str
    ready: bool = False


class LobbyStateManager:
    def __init__(self, max_players: int = 4) -> None:
        self.max_players = max(2, max_players)
        self.room_code = ""
        self.host_id: Optional[int] = None
        self.players: Dict[int, LobbyPlayer] = {}

    def create_lobby(self, host_id: int, host_name: str, code: str = "SWARM1") -> Dict[str, object]:
        self.room_code, self.host_id = code.upper(), host_id
        self.players.clear()
        self.join_player(host_id, host_name)
        return self.snapshot()

    def join_player(self, peer_id: int, name: str) -> bool:
        if len(self.players) >= self.max_players and peer_id not in self.players:
            return False
        self.players[peer_id] = LobbyPlayer(peer_id=peer_id, name=name, ready=False)
        return True

    def leave_player(self, peer_id: int) -> None:
        self.players.pop(peer_id, None)
        if peer_id == self.host_id:
            self.host_id = next(iter(self.players.keys()), None)

    def set_ready(self, peer_id: int, ready: bool) -> bool:
        if peer_id not in self.players:
            return False
        self.players[peer_id].ready = bool(ready)
        return True

    def can_start_match(self) -> bool:
        return len(self.players) >= 2 and all(p.ready for p in self.players.values())

    def snapshot(self) -> Dict[str, object]:
        return {
            "room_code": self.room_code,
            "host_id": self.host_id,
            "players": [{"peer_id": p.peer_id, "name": p.name, "ready": p.ready} for p in self.players.values()],
        }


def run_smoke_test() -> None:
    lobby = LobbyStateManager(max_players=4)
    lobby.create_lobby(1, "Host")
    assert lobby.join_player(2, "Guest") and not lobby.can_start_match()
    lobby.set_ready(1, True)
    lobby.set_ready(2, True)
    assert lobby.can_start_match()
    lobby.leave_player(1)
    assert lobby.host_id == 2
    print("OK: lobby_state_manager")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
