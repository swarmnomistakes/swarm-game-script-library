// Swarm Game Script Library | Fixed Tick Network Clock (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use TickClock.cs alongside TickSmoother.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using UnityEngine;

public class TickClock
{
    public readonly float TickRate;
    public readonly float FixedDt;
    public float Accumulator { get; private set; }
    public int TickIndex { get; private set; }

    public TickClock(float tickRate = 60f)
    {
        TickRate = Mathf.Max(1f, tickRate);
        FixedDt = 1f / TickRate;
    }

    public int Advance(float delta, int maxSteps = 8)
    {
        Accumulator += Mathf.Max(0f, delta);
        int steps = 0;
        while (Accumulator >= FixedDt && steps < maxSteps)
        {
            Accumulator -= FixedDt;
            TickIndex++;
            steps++;
        }
        return steps;
    }
}
