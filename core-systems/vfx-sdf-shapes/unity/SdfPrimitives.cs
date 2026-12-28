// Swarm Game Script Library | 2D SDF Shape Math (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use SdfPrimitives.cs alongside SdfOps.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using UnityEngine;

public static class SdfPrimitives
{
    public static float SdCircle(Vector2 p, float r) => p.magnitude - r;

    public static float SdBox(Vector2 p, Vector2 halfSize)
    {
        Vector2 d = new Vector2(Mathf.Abs(p.x), Mathf.Abs(p.y)) - halfSize;
        float outside = new Vector2(Mathf.Max(d.x, 0f), Mathf.Max(d.y, 0f)).magnitude;
        float inside = Mathf.Min(Mathf.Max(d.x, d.y), 0f);
        return outside + inside;
    }

    public static float RoundedBox(Vector2 p, Vector2 halfSize, float radius)
    {
        float r = Mathf.Max(0f, radius);
        return SdBox(p, halfSize - new Vector2(r, r)) - r;
    }
}
