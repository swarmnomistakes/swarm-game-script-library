// Swarm Game Script Library | Deterministic State Checksum (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use StateChecksum.cs alongside ChecksumCompare.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

public static class StateChecksum
{
    public static uint Fnv1a32(int[] values)
    {
        uint h = 2166136261u;
        for (int i = 0; i < values.Length; i++)
        {
            unchecked { h = (h ^ (uint)values[i]) * 16777619u; }
        }
        return h;
    }
}
