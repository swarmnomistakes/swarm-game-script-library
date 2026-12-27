// Swarm Game Script Library | Fixed Tick Network Clock Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for TickClock.cs.

using UnityEngine;

public class TickSmoother
{
    public float Offset { get; private set; }

    public float UpdateOffset(float measuredError, float gain = 0.1f)
    {
        Offset += (measuredError - Offset) * Mathf.Clamp01(gain);
        return Offset;
    }
}
