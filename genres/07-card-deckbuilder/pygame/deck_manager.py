# Swarm Game Script Library | Card Deck and Hand Manager (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import Card and DeckManager in your Pygame deckbuilder.
#   2. Headless check: python deck_manager.py --smoke-test.

import argparse
import random
from dataclasses import dataclass
from typing import List, Optional


@dataclass(frozen=True)
class Card:
    card_id: str
    title: str
    cost: int = 1
    damage: int = 0
    block: int = 0


class DeckManager:
    def __init__(self, cards: List[Card], seed: Optional[int] = None) -> None:
        self._rng = random.Random(seed)
        self.draw_pile: List[Card] = list(cards)
        self.hand: List[Card] = []
        self.discard_pile: List[Card] = []
        self._rng.shuffle(self.draw_pile)

    def draw(self, count: int) -> List[Card]:
        drawn: List[Card] = []
        for _ in range(max(0, count)):
            if not self.draw_pile:
                if not self.discard_pile:
                    break
                self.draw_pile = self.discard_pile[:]
                self.discard_pile.clear()
                self._rng.shuffle(self.draw_pile)
            card = self.draw_pile.pop()
            self.hand.append(card)
            drawn.append(card)
        return drawn

    def play(self, index: int) -> Optional[Card]:
        if index < 0 or index >= len(self.hand):
            return None
        card = self.hand.pop(index)
        self.discard_pile.append(card)
        return card

    def discard_hand(self) -> None:
        self.discard_pile.extend(self.hand)
        self.hand.clear()


def run_smoke_test() -> None:
    cards = [Card("strike", "Strike", 1, 6, 0) for _ in range(5)]
    deck = DeckManager(cards, seed=42)
    assert len(deck.draw(3)) == 3 and deck.play(0) is not None
    deck.discard_hand()
    assert len(deck.draw(4)) == 4
    print("OK: deck_manager")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
