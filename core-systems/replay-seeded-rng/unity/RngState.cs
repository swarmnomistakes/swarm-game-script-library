// Swarm Game Script Library | Deterministic Seeded PRNG Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for SeededRng.cs.

public static class RngState
{
    public static uint Save(SeededRng rng) => rng.State;
    public static void Restore(SeededRng rng, uint savedState) => rng.State = savedState;
}
