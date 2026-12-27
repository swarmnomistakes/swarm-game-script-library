// Swarm Game Script Library | Multi-Stop Color Ramp (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use ColorRamp.cs alongside ColorBlend.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System.Collections.Generic;
using UnityEngine;

public static class ColorRamp
{
    public static Color Sample(List<(float Pos, Color Col)> stops, float t)
    {
        if (stops == null || stops.Count == 0) return Color.white;
        float x = Mathf.Clamp01(t);
        if (x <= stops[0].Pos) return stops[0].Col;
        for (int i = 0; i < stops.Count - 1; i++)
        {
            var a = stops[i];
            var b = stops[i + 1];
            if (x >= a.Pos && x <= b.Pos)
            {
                float u = (x - a.Pos) / Mathf.Max(0.0001f, b.Pos - a.Pos);
                return Color.Lerp(a.Col, b.Col, u);
            }
        }
        return stops[stops.Count - 1].Col;
    }
}
