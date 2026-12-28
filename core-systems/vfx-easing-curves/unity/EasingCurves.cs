// Swarm Game Script Library | Easing Curve Library (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use EasingCurves.cs alongside BounceCurves.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using UnityEngine;

public static class EasingCurves
{
    public static float InOutCubic(float t)
    {
        float x = Mathf.Clamp01(t);
        return x < 0.5f ? 4f * x * x * x : 1f - Mathf.Pow(-2f * x + 2f, 3f) * 0.5f;
    }

    public static float OutBack(float t)
    {
        float x = Mathf.Clamp01(t);
        const float c1 = 1.70158f;
        const float c3 = c1 + 1f;
        return 1f + c3 * Mathf.Pow(x - 1f, 3f) + c1 * Mathf.Pow(x - 1f, 2f);
    }

    public static float InOutQuint(float t)
    {
        float x = Mathf.Clamp01(t);
        return x < 0.5f ? 16f * Mathf.Pow(x, 5f) : 1f - Mathf.Pow(-2f * x + 2f, 5f) * 0.5f;
    }

    public static float OutElastic(float t)
    {
        float x = Mathf.Clamp01(t);
        if (x == 0f || x == 1f) return x;
        const float c4 = (2f * Mathf.PI) / 3f;
        return Mathf.Pow(2f, -10f * x) * Mathf.Sin((x * 10f - 0.75f) * c4) + 1f;
    }
}
