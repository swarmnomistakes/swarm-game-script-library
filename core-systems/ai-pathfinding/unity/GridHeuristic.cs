// Swarm Game Script Library | Grid A* Pathfinding Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for GridAstar.cs.

using System;
using System.Collections.Generic;
using UnityEngine;

public static class GridHeuristic
{
    public static int Manhattan(Vector2Int a, Vector2Int b)
    {
        return Math.Abs(a.x - b.x) + Math.Abs(a.y - b.y);
    }

    public static bool InBounds(Vector2Int p, int w, int h)
    {
        return p.x >= 0 && p.y >= 0 && p.x < w && p.y < h;
    }

    public static bool IsBlocked(Vector2Int p, int w, int h, HashSet<Vector2Int> blocked)
    {
        if (!InBounds(p, w, h)) return true;
        return blocked != null && blocked.Contains(p);
    }

    public static bool IsWalkable(Vector2Int p, int w, int h, HashSet<Vector2Int> blocked)
    {
        return !IsBlocked(p, w, h, blocked);
    }

    public static List<Vector2Int> Neighbors4(Vector2Int p, int w, int h)
    {
        List<Vector2Int> outList = new List<Vector2Int>();
        Vector2Int[] dirs = { Vector2Int.right, Vector2Int.left, Vector2Int.up, Vector2Int.down };
        for (int i = 0; i < dirs.Length; i++)
        {
            Vector2Int n = p + dirs[i];
            if (InBounds(n, w, h)) outList.Add(n);
        }
        return outList;
    }
}
