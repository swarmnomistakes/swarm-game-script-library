// Swarm Game Script Library | Delta State Compressor Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for DeltaEncoder.cs.

using UnityEngine;

public static class DeltaQuantize
{
    public static int Pack(float value, float step = 0.01f)
    {
        return Mathf.RoundToInt(value / Mathf.Max(0.0001f, step));
    }

    public static float Unpack(int packed, float step = 0.01f)
    {
        return packed * Mathf.Max(0.0001f, step);
    }
}
