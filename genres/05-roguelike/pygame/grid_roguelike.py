#!/usr/bin/env python3
"""Swarm Game Script Library | Grid Roguelike Baseline (Python 3, Pygame)

License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/

Setup:
    pip install pygame-ce   (or: pip install pygame)
    python grid_roguelike.py

Controls: arrow keys or WASD to move one tile, bump an enemy to attack it,
R to start a new run, Esc to quit.

Headless smoke test (no window, used by automated checks):
    SDL_VIDEODRIVER=dummy python grid_roguelike.py --smoke-test
"""
import argparse
import random
import sys

import pygame

TILE = 32
COLS, ROWS = 25, 18
HUD = 40
FPS = 30

WALL = "#"
FLOOR = "."

COLORS = {
    WALL: (45, 50, 70),
    FLOOR: (18, 20, 32),
    "player": (80, 200, 255),
    "enemy": (235, 80, 90),
    "bg": (8, 9, 16),
    "text": (230, 230, 240),
}

DIRS = {
    pygame.K_UP: (0, -1), pygame.K_w: (0, -1),
    pygame.K_DOWN: (0, 1), pygame.K_s: (0, 1),
    pygame.K_LEFT: (-1, 0), pygame.K_a: (-1, 0),
    pygame.K_RIGHT: (1, 0), pygame.K_d: (1, 0),
}


class Actor:
    def __init__(self, x, y, hp, attack, kind):
        self.x = x
        self.y = y
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.kind = kind

    @property
    def alive(self):
        return self.hp > 0


class Game:
    """Turn based grid roguelike: every player action lets each enemy act once."""

    def __init__(self, seed=None):
        self.rng = random.Random(seed)
        self.turn = 0
        self.message = "Find and defeat every enemy."
        self.tiles = self._generate_map()
        floors = [(x, y) for y in range(ROWS) for x in range(COLS) if self.tiles[y][x] == FLOOR]
        self.rng.shuffle(floors)
        px, py = floors.pop()
        self.player = Actor(px, py, hp=20, attack=4, kind="player")
        self.enemies = [Actor(x, y, hp=6, attack=2, kind="enemy") for x, y in floors[:8]]

    def _generate_map(self):
        tiles = [[WALL if x in (0, COLS - 1) or y in (0, ROWS - 1) else FLOOR
                  for x in range(COLS)] for y in range(ROWS)]
        # Scatter small wall blocks but keep the map connected enough for a baseline.
        for _ in range(28):
            x = self.rng.randrange(2, COLS - 2)
            y = self.rng.randrange(2, ROWS - 2)
            tiles[y][x] = WALL
        return tiles

    def is_walkable(self, x, y):
        return 0 <= x < COLS and 0 <= y < ROWS and self.tiles[y][x] == FLOOR

    def enemy_at(self, x, y):
        for e in self.enemies:
            if e.alive and e.x == x and e.y == y:
                return e
        return None

    @property
    def game_over(self):
        return not self.player.alive

    @property
    def victory(self):
        return self.player.alive and not any(e.alive for e in self.enemies)

    def player_move(self, dx, dy):
        if self.game_over or self.victory:
            return
        tx, ty = self.player.x + dx, self.player.y + dy
        target = self.enemy_at(tx, ty)
        if target is not None:
            target.hp -= self.player.attack
            self.message = "You hit an enemy for %d." % self.player.attack
            if not target.alive:
                self.message = "Enemy defeated."
        elif self.is_walkable(tx, ty):
            self.player.x, self.player.y = tx, ty
        else:
            return  # bumping a wall costs no turn
        self.turn += 1
        self._enemy_turns()

    def _enemy_turns(self):
        for e in self.enemies:
            if not e.alive or not self.player.alive:
                continue
            dx = self.player.x - e.x
            dy = self.player.y - e.y
            if abs(dx) + abs(dy) == 1:
                self.player.hp -= e.attack
                self.message = "An enemy hits you for %d." % e.attack
                continue
            if abs(dx) + abs(dy) > 8:
                continue  # enemies only chase when the player is near
            step_x = (1 if dx > 0 else -1 if dx < 0 else 0, 0)
            step_y = (0, 1 if dy > 0 else -1 if dy < 0 else 0)
            options = [step_x, step_y] if abs(dx) >= abs(dy) else [step_y, step_x]
            for sx, sy in options:
                if sx == 0 and sy == 0:
                    continue
                nx, ny = e.x + sx, e.y + sy
                if self.is_walkable(nx, ny) and self.enemy_at(nx, ny) is None \
                        and (nx, ny) != (self.player.x, self.player.y):
                    e.x, e.y = nx, ny
                    break


def draw(screen, font, game):
    screen.fill(COLORS["bg"])
    for y in range(ROWS):
        for x in range(COLS):
            pygame.draw.rect(screen, COLORS[game.tiles[y][x]], (x * TILE, y * TILE, TILE - 1, TILE - 1))
    for e in game.enemies:
        if e.alive:
            pygame.draw.rect(screen, COLORS["enemy"], (e.x * TILE + 4, e.y * TILE + 4, TILE - 9, TILE - 9))
    p = game.player
    pygame.draw.rect(screen, COLORS["player"], (p.x * TILE + 4, p.y * TILE + 4, TILE - 9, TILE - 9))
    status = "HP %d/%d   Turn %d   Enemies %d   %s" % (
        max(p.hp, 0), p.max_hp, game.turn, sum(1 for e in game.enemies if e.alive), game.message)
    if game.game_over:
        status = "You died on turn %d. Press R to restart." % game.turn
    elif game.victory:
        status = "Victory in %d turns. Press R to play again." % game.turn
    screen.blit(font.render(status, True, COLORS["text"]), (8, ROWS * TILE + 10))


def smoke_test(steps=300):
    """Runs the rules without a window and checks basic invariants."""
    game = Game(seed=7)
    rng = random.Random(1)
    moves = [(0, -1), (0, 1), (-1, 0), (1, 0)]
    for _ in range(steps):
        game.player_move(*rng.choice(moves))
        assert game.is_walkable(game.player.x, game.player.y)
        occupied = [(e.x, e.y) for e in game.enemies if e.alive]
        assert len(occupied) == len(set(occupied)), "enemies overlap"
        if game.game_over or game.victory:
            game = Game(seed=rng.randrange(1000))
    screen = pygame.display.set_mode((COLS * TILE, ROWS * TILE + HUD))
    draw(screen, pygame.font.Font(None, 22), game)
    print("smoke test ok: turns=%d player_hp=%d" % (game.turn, game.player.hp))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Grid roguelike baseline")
    parser.add_argument("--smoke-test", action="store_true", help="run headless checks and exit")
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args(argv)

    pygame.init()
    if args.smoke_test:
        code = smoke_test()
        pygame.quit()
        return code

    screen = pygame.display.set_mode((COLS * TILE, ROWS * TILE + HUD))
    pygame.display.set_caption("Swarm Grid Roguelike Baseline")
    font = pygame.font.Font(None, 22)
    clock = pygame.time.Clock()
    game = Game(seed=args.seed)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    game = Game()
                elif event.key in DIRS:
                    game.player_move(*DIRS[event.key])
        draw(screen, font, game)
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    return 0


if __name__ == "__main__":
    sys.exit(main())
