// Swarm Game Script Library | Grid A* Pathfinding (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use GridAstar.cs alongside GridHeuristic.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System.Collections.Generic;
using UnityEngine;

public static class GridAstar
{
    public static List<Vector2Int> FindPath(Vector2Int start, Vector2Int goal, int width, int height, HashSet<Vector2Int> blocked)
    {
        if (width <= 0 || height <= 0) return new List<Vector2Int>();
        if (GridHeuristic.IsBlocked(start, width, height, blocked) || GridHeuristic.IsBlocked(goal, width, height, blocked))
            return new List<Vector2Int>();
        List<Vector2Int> open = new List<Vector2Int> { start };
        Dictionary<Vector2Int, Vector2Int> cameFrom = new Dictionary<Vector2Int, Vector2Int>();
        Dictionary<Vector2Int, int> gScore = new Dictionary<Vector2Int, int> { { start, 0 } };
        while (open.Count > 0)
        {
            int best = 0;
            int bestF = gScore[open[0]] + GridHeuristic.Manhattan(open[0], goal);
            for (int i = 1; i < open.Count; i++)
            {
                int f = gScore[open[i]] + GridHeuristic.Manhattan(open[i], goal);
                if (f < bestF) { bestF = f; best = i; }
            }
            Vector2Int cur = open[best];
            open.RemoveAt(best);
            if (cur == goal)
            {
                List<Vector2Int> path = new List<Vector2Int> { cur };
                while (cameFrom.ContainsKey(cur)) { cur = cameFrom[cur]; path.Add(cur); }
                path.Reverse();
                return path;
            }
            List<Vector2Int> neighbors = GridHeuristic.Neighbors4(cur, width, height);
            for (int i = 0; i < neighbors.Count; i++)
            {
                Vector2Int n = neighbors[i];
                if (GridHeuristic.IsBlocked(n, width, height, blocked)) continue;
                int ng = gScore[cur] + 1;
                int existing;
                if (!gScore.TryGetValue(n, out existing) || ng < existing)
                {
                    cameFrom[n] = cur;
                    gScore[n] = ng;
                    if (!open.Contains(n)) open.Add(n);
                }
            }
        }
        return new List<Vector2Int>();
    }
}
