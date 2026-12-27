// Swarm Game Script Library | RTS Grid AStar Pathfinder (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach GridAStarPathfinder to a map GameObject or call FindPath() from units.
//   2. No Input System dependency; uses 4 directional Manhattan AStar.

using System.Collections.Generic;
using UnityEngine;

public class GridAStarPathfinder : MonoBehaviour
{
    [SerializeField] private int width = 32;
    [SerializeField] private int height = 32;
    private readonly HashSet<Vector2Int> blocked = new HashSet<Vector2Int>();

    public void SetBlocked(Vector2Int cell, bool isBlocked) { if (isBlocked) blocked.Add(cell); else blocked.Remove(cell); }

    public List<Vector2Int> FindPath(Vector2Int start, Vector2Int goal)
    {
        List<Vector2Int> open = new List<Vector2Int>();
        HashSet<Vector2Int> closed = new HashSet<Vector2Int>();
        Dictionary<Vector2Int, Vector2Int> cameFrom = new Dictionary<Vector2Int, Vector2Int>();
        Dictionary<Vector2Int, int> gScore = new Dictionary<Vector2Int, int>();
        open.Add(start); gScore[start] = 0;
        Vector2Int[] dirs = new Vector2Int[] { new Vector2Int(1, 0), new Vector2Int(-1, 0), new Vector2Int(0, 1), new Vector2Int(0, -1) };

        while (open.Count > 0)
        {
            int bestIdx = 0;
            int bestF = gScore[open[0]] + Heuristic(open[0], goal);
            for (int i = 1; i < open.Count; i++)
            {
                int f = gScore[open[i]] + Heuristic(open[i], goal);
                if (f < bestF) { bestF = f; bestIdx = i; }
            }
            Vector2Int current = open[bestIdx];
            if (current == goal) return Reconstruct(cameFrom, current);
            open.RemoveAt(bestIdx); closed.Add(current);
            for (int d = 0; d < dirs.Length; d++)
            {
                Vector2Int next = current + dirs[d];
                if (next.x < 0 || next.y < 0 || next.x >= width || next.y >= height) continue;
                if (blocked.Contains(next) || closed.Contains(next)) continue;
                int tg = gScore[current] + 1;
                if (!gScore.ContainsKey(next) || tg < gScore[next])
                {
                    cameFrom[next] = current; gScore[next] = tg;
                    if (!open.Contains(next)) open.Add(next);
                }
            }
        }
        return new List<Vector2Int>();
    }

    private int Heuristic(Vector2Int a, Vector2Int b) { return Mathf.Abs(a.x - b.x) + Mathf.Abs(a.y - b.y); }

    private List<Vector2Int> Reconstruct(Dictionary<Vector2Int, Vector2Int> cameFrom, Vector2Int current)
    {
        List<Vector2Int> path = new List<Vector2Int>();
        path.Add(current);
        while (cameFrom.ContainsKey(current)) { current = cameFrom[current]; path.Add(current); }
        path.Reverse();
        return path;
    }
}
