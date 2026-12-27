# Swarm Game Script Library | Idle Clicker Economy (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import ClickerEconomy in your Pygame idle clicker.
#   2. Headless check: python clicker_economy.py --smoke-test.

import argparse
from dataclasses import dataclass
from typing import Dict


@dataclass
class Generator:
    gen_id: str
    base_cost: float
    rate: float
    growth: float = 1.15
    count: int = 0

    def current_cost(self) -> float:
        return self.base_cost * (self.growth ** self.count)


class ClickerEconomy:
    def __init__(self, click_power: float = 1.0, prestige_multiplier: float = 1.0) -> None:
        self.click_power, self.prestige_multiplier = click_power, prestige_multiplier
        self.currency, self.lifetime_earned = 0.0, 0.0
        self.generators: Dict[str, Generator] = {}

    def add_generator(self, gen_id: str, base_cost: float, rate: float, growth: float = 1.15) -> None:
        self.generators[gen_id] = Generator(gen_id, max(1.0, base_cost), max(0.0, rate), max(1.01, growth))

    def income_per_second(self) -> float:
        return sum(g.rate * g.count for g in self.generators.values()) * self.prestige_multiplier

    def click(self) -> float:
        gain = self.click_power * self.prestige_multiplier
        self.currency += gain
        self.lifetime_earned += gain
        return gain

    def buy_generator(self, gen_id: str) -> bool:
        g = self.generators.get(gen_id)
        if g is None or self.currency < g.current_cost():
            return False
        self.currency -= g.current_cost()
        g.count += 1
        return True

    def tick(self, dt: float) -> float:
        gain = self.income_per_second() * max(0.0, float(dt))
        self.currency += gain
        self.lifetime_earned += gain
        return gain


def run_smoke_test() -> None:
    eco = ClickerEconomy(click_power=5.0)
    eco.add_generator("bot", base_cost=10.0, rate=2.0)
    eco.click()
    eco.click()
    assert eco.buy_generator("bot") and eco.tick(5.0) == 10.0
    print("OK: clicker_economy")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
