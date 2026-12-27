// Swarm Game Script Library | Deterministic Seeded PRNG (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use SeededRng.cs alongside RngState.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

public class SeededRng
{
    public uint State { get; set; }

    public SeededRng(uint seed = 1u) { State = seed; }

    public uint NextU32()
    {
        unchecked { State = State * 1664525u + 1013904223u; }
        return State;
    }

    public float NextFloat() => NextU32() / 4294967296f;
}
