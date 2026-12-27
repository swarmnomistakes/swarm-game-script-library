# Swarm Game Script Library | Survival Vitals and Day Cycle (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import SurvivalVitals in your Pygame survival game.
#   2. Headless check: python survival_vitals.py --smoke-test.

import argparse


class SurvivalVitals:
    def __init__(self, max_health: float = 100.0, day_length: float = 120.0) -> None:
        self.max_health = max(1.0, max_health)
        self.health, self.hunger, self.thirst = self.max_health, 100.0, 100.0
        self.hunger_drain, self.thirst_drain, self.starve_damage = 0.8, 1.2, 2.5
        self.day_length = max(1.0, day_length)
        self.day, self.time_of_day = 1, 0.25

    @property
    def is_night(self) -> bool:
        return self.time_of_day < 0.2 or self.time_of_day >= 0.75

    def tick(self, dt: float) -> None:
        if self.health <= 0.0:
            return
        d = max(0.0, float(dt))
        self.hunger = max(0.0, self.hunger - self.hunger_drain * d)
        self.thirst = max(0.0, self.thirst - self.thirst_drain * d)
        if self.hunger <= 0.0 or self.thirst <= 0.0:
            self.health = max(0.0, self.health - self.starve_damage * d)
        self.time_of_day += d / self.day_length
        while self.time_of_day >= 1.0:
            self.time_of_day -= 1.0
            self.day += 1

    def consume(self, food: float = 0.0, water: float = 0.0, heal: float = 0.0) -> None:
        self.hunger = max(0.0, min(100.0, self.hunger + food))
        self.thirst = max(0.0, min(100.0, self.thirst + water))
        self.health = max(0.0, min(self.max_health, self.health + heal))


def run_smoke_test() -> None:
    v = SurvivalVitals(day_length=10.0)
    v.tick(10.0)
    assert v.day == 2 and v.hunger < 100.0
    v.consume(food=20.0, water=20.0)
    assert v.hunger == 100.0
    print("OK: survival_vitals")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
