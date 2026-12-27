// Swarm Game Script Library | Combat Damage and I-Frames (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use DamageCalculator.cs alongside IframeTimer.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using UnityEngine;

public static class DamageCalculator
{
    public static float Compute(float rawDamage, float armor, float critMult)
    {
        if (rawDamage <= 0f) return 0f;
        float scaled = rawDamage * Mathf.Max(1f, critMult);
        float reduction = 100f / (100f + Mathf.Max(0f, armor));
        return Mathf.Max(1f, scaled * reduction);
    }
}
