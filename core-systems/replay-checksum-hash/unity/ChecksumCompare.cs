// Swarm Game Script Library | Deterministic State Checksum Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for StateChecksum.cs.

public static class ChecksumCompare
{
    public static bool Matches(uint expected, uint actual) => expected == actual;
}
