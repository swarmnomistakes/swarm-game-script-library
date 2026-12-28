# Swarm Game Script Library | Card Turn and Effect Resolver (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import CardTurnResolver alongside deck_manager.py.
#   2. Headless check: python card_turn_resolver.py --smoke-test.

import argparse


class CardTurnResolver:
    def __init__(self, max_energy: int = 3, player_hp: int = 60, enemy_hp: int = 50) -> None:
        self.max_energy = max(1, max_energy)
        self.energy, self.player_hp, self.enemy_hp = self.max_energy, max(0, player_hp), max(0, enemy_hp)
        self.block, self.turn = 0, 0

    @property
    def is_combat_over(self) -> bool:
        return self.player_hp <= 0 or self.enemy_hp <= 0

    def start_turn(self) -> None:
        if self.is_combat_over:
            return
        self.turn += 1
        self.energy = self.max_energy
        self.block = 0

    def play_card(self, cost: int, damage: int = 0, block: int = 0) -> bool:
        if self.is_combat_over:
            return False
        if not isinstance(cost, int) or isinstance(cost, bool) or cost < 0 or cost > self.energy:
            return False
        self.energy -= cost
        self.enemy_hp = max(0, self.enemy_hp - max(0, damage))
        self.block += max(0, block)
        return True

    def apply_enemy_hit(self, raw_damage: int) -> int:
        if self.is_combat_over:
            return 0
        dmg = max(0, raw_damage)
        absorbed = min(self.block, dmg)
        self.block -= absorbed
        taken = dmg - absorbed
        self.player_hp = max(0, self.player_hp - taken)
        return taken


def run_smoke_test() -> None:
    combat = CardTurnResolver(max_energy=3, player_hp=50, enemy_hp=40)
    combat.start_turn()
    assert combat.play_card(-1, damage=5) is False and combat.energy == 3
    assert combat.play_card(1, damage=8) and combat.play_card(1, block=5)
    assert combat.apply_enemy_hit(9) == 4 and combat.player_hp == 46
    assert combat.play_card(1, damage=100) is True and combat.enemy_hp == 0
    assert combat.play_card(0, damage=5) is False
    print("OK: card_turn_resolver")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
