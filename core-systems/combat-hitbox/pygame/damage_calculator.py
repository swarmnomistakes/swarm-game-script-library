# Swarm Game Script Library | Combat Damage and I-Frames (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use damage_calculator.py alongside iframe_timer.py in your pygame project.
# 2. Run headless check: python3 damage_calculator.py --smoke-test

from dataclasses import dataclass
import sys


class DamageType:
    PHYSICAL = "physical"
    FIRE = "fire"
    ICE = "ice"
    TRUE = "true"


@dataclass
class DamagePacket:
    amount: float
    damage_type: str = DamageType.PHYSICAL
    crit_mult: float = 1.0
    source_id: str = ""


def compute_damage(raw_damage, armor=0.0, crit_mult=1.0):
    if raw_damage <= 0:
        return 0.0
    scaled = raw_damage * max(1.0, crit_mult)
    return max(1.0, scaled * (100.0 / (100.0 + max(0.0, armor))))


def compute_packet(packet, armor=0.0, resistances=None):
    if packet is None or packet.amount <= 0:
        return 0.0
    if packet.damage_type == DamageType.TRUE:
        return max(1.0, packet.amount * max(1.0, packet.crit_mult))
    eff_armor = armor if packet.damage_type == DamageType.PHYSICAL else 0.0
    base = compute_damage(packet.amount, eff_armor, packet.crit_mult)
    resist = max(-1.0, min(0.9, float((resistances or {}).get(packet.damage_type, 0.0))))
    return max(1.0, base * (1.0 - resist))


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    assert abs(compute_damage(100.0, 100.0, 1.0) - 50.0) < 0.01
    pkt = DamagePacket(100.0, DamageType.FIRE, 1.5, "mage")
    assert abs(compute_packet(pkt, armor=100.0, resistances={DamageType.FIRE: 0.5}) - 75.0) < 0.01
    assert abs(compute_packet(DamagePacket(40.0, DamageType.TRUE), armor=200.0) - 40.0) < 0.01
    print("damage_calculator smoke test ok")
