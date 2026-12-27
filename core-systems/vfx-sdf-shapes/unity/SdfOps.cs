// Swarm Game Script Library | 2D SDF Shape Math Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for SdfPrimitives.cs.

using UnityEngine;

public static class SdfOps
{
    public static float SmoothUnion(float d1, float d2, float k)
    {
        float kk = Mathf.Max(0.0001f, k);
        float h = Mathf.Clamp01(0.5f + 0.5f * (d2 - d1) / kk);
        return Mathf.Lerp(d2, d1, h) - kk * h * (1f - h);
    }
}
