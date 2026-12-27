# Swarm Game Script Library | Arcade Vehicle Physics (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import ArcadeVehicle in your Pygame racing game.
#   2. Headless check: python arcade_vehicle.py --smoke-test.

import argparse
import math


class ArcadeVehicle:
    def __init__(self, x: float = 0.0, y: float = 0.0, max_speed: float = 420.0) -> None:
        self.x, self.y, self.angle = x, y, 0.0
        self.vx, self.vy, self.speed = 0.0, 0.0, 0.0
        self.max_speed, self.accel, self.brake, self.drag = max_speed, 360.0, 520.0, 140.0
        self.turn_rate, self.grip = 3.1, 6.0

    def step(self, throttle: float, steer: float, dt: float) -> None:
        d = max(0.0, float(dt))
        if throttle > 0.0:
            self.speed = min(self.max_speed, self.speed + throttle * self.accel * d)
        elif throttle < 0.0:
            self.speed = max(-self.max_speed * 0.4, self.speed + throttle * self.brake * d)
        elif abs(self.speed) <= self.drag * d:
            self.speed = 0.0
        else:
            self.speed -= (1.0 if self.speed > 0 else -1.0) * self.drag * d
        factor = min(1.0, abs(self.speed) / max(1.0, self.max_speed * 0.35))
        self.angle += steer * self.turn_rate * factor * (1.0 if self.speed >= 0 else -1.0) * d
        blend = min(1.0, self.grip * d)
        self.vx += (math.cos(self.angle) * self.speed - self.vx) * blend
        self.vy += (math.sin(self.angle) * self.speed - self.vy) * blend
        self.x += self.vx * d
        self.y += self.vy * d


def run_smoke_test() -> None:
    car = ArcadeVehicle()
    for _ in range(30):
        car.step(1.0, 0.25, 1.0 / 60.0)
    assert car.speed > 100.0 and car.x > 10.0 and car.angle > 0.0
    print("OK: arcade_vehicle")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
