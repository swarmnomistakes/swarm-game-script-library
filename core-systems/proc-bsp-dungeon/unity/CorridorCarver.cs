// Swarm Game Script Library | BSP Dungeon Splitter Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for BspDungeon.cs.

using System.Collections.Generic;
using UnityEngine;

public static class CorridorCarver
{
    public static List<Vector2Int> LPath(Vector2Int a, Vector2Int b)
    {
        var pts = new List<Vector2Int>();
        int x = a.x;
        int sx = b.x >= a.x ? 1 : -1;
        while (x != b.x) { pts.Add(new Vector2Int(x, a.y)); x += sx; }
        int y = a.y;
        int sy = b.y >= a.y ? 1 : -1;
        while (y != b.y) { pts.Add(new Vector2Int(b.x, y)); y += sy; }
        pts.Add(b);
        return pts;
    }
}
