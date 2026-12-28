// Swarm Game Script Library | Network Snapshot Buffer Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for SnapshotBuffer.cs.

using System.Collections.Generic;
using UnityEngine;

public static class SnapshotLerp
{
    public static Vector2 Sample(List<(float Time, Vector2 Pos)> items, float renderTime)
    {
        if (items == null || items.Count == 0) return Vector2.zero;
        if (renderTime <= items[0].Time) return items[0].Pos;
        int last = items.Count - 1;
        if (renderTime >= items[last].Time) return items[last].Pos;
        for (int i = 0; i < last; i++)
        {
            var a = items[i];
            var b = items[i + 1];
            if (renderTime >= a.Time && renderTime <= b.Time)
            {
                float span = b.Time - a.Time;
                if (span == 0f) return b.Pos;
                float alpha = (renderTime - a.Time) / span;
                return Vector2.Lerp(a.Pos, b.Pos, alpha);
            }
        }
        return items[last].Pos;
    }
}
