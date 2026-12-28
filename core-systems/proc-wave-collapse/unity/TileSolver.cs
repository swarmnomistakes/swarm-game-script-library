// Swarm Game Script Library | Adjacency Tile Solver (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use TileSolver.cs alongside AdjacencyRules.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System.Collections.Generic;

public static class TileSolver
{
    public static int LowestEntropyIndex(List<HashSet<string>> candidates)
    {
        int bestIdx = -1;
        int bestCount = int.MaxValue;
        for (int i = 0; i < candidates.Count; i++)
        {
            int count = candidates[i].Count;
            if (count > 1 && count < bestCount) { bestCount = count; bestIdx = i; }
        }
        return bestIdx;
    }

    public static bool HasContradiction(List<HashSet<string>> candidates)
    {
        for (int i = 0; i < candidates.Count; i++) if (candidates[i].Count == 0) return true;
        return false;
    }

    public static bool SolveGrid(int width, int height, List<string> allTiles, Dictionary<string, HashSet<string>> adjacency, out List<string> solvedGrid, int seed = 1)
    {
        solvedGrid = new List<string>();
        if (width <= 0 || height <= 0 || (long)width * height > int.MaxValue ||
            allTiles == null || allTiles.Count == 0 || adjacency == null) return false;
        var mutual = new Dictionary<string, HashSet<string>>();
        foreach (string tile in allTiles)
        {
            var neighbors = new HashSet<string>();
            if (tile != null && adjacency.TryGetValue(tile, out var forward) && forward != null)
            {
                foreach (string neighbor in forward)
                {
                    if (neighbor != null && adjacency.TryGetValue(neighbor, out var reverse) &&
                        reverse != null && reverse.Contains(tile)) neighbors.Add(neighbor);
                }
            }
            if (tile == null) return false;
            mutual[tile] = neighbors;
        }
        adjacency = mutual;
        var rng = new System.Random(seed);
        var cells = new List<HashSet<string>>(width * height);
        var initQueue = new Queue<int>();
        for (int i = 0; i < width * height; i++) { cells.Add(new HashSet<string>(allTiles)); initQueue.Enqueue(i); }
        while (initQueue.Count > 0)
        {
            int cur = initQueue.Dequeue();
            int cx = cur % width, cy = cur / width;
            var allowed = new HashSet<string>();
            foreach (string t in cells[cur]) { if (adjacency.TryGetValue(t, out var nbs)) allowed.UnionWith(nbs); }
            int[,] dirs0 = { { 1, 0 }, { -1, 0 }, { 0, 1 }, { 0, -1 } };
            for (int d = 0; d < 4; d++)
            {
                int nx = cx + dirs0[d, 0], ny = cy + dirs0[d, 1];
                if (nx < 0 || ny < 0 || nx >= width || ny >= height) continue;
                int nidx = ny * width + nx;
                var filtered = AdjacencyRules.IntersectAllowed(cells[nidx], allowed);
                if (filtered.Count == 0) return false;
                if (filtered.Count < cells[nidx].Count) { cells[nidx] = filtered; initQueue.Enqueue(nidx); }
            }
        }

        while (true)
        {
            if (HasContradiction(cells)) return false;
            int idx = LowestEntropyIndex(cells);
            if (idx == -1) break;
            var opts = new List<string>(cells[idx]);
            string pick = opts[rng.Next(opts.Count)];
            cells[idx] = new HashSet<string> { pick };
            var queue = new Queue<int>();
            queue.Enqueue(idx);
            while (queue.Count > 0)
            {
                int cur = queue.Dequeue();
                int cx = cur % width, cy = cur / width;
                var allowed = new HashSet<string>();
                foreach (string t in cells[cur])
                {
                    if (adjacency.TryGetValue(t, out var nbs)) allowed.UnionWith(nbs);
                }
                int[,] dirs = { { 1, 0 }, { -1, 0 }, { 0, 1 }, { 0, -1 } };
                for (int d = 0; d < 4; d++)
                {
                    int nx = cx + dirs[d, 0], ny = cy + dirs[d, 1];
                    if (nx < 0 || ny < 0 || nx >= width || ny >= height) continue;
                    int nidx = ny * width + nx;
                    var filtered = AdjacencyRules.IntersectAllowed(cells[nidx], allowed);
                    if (filtered.Count == 0) return false;
                    if (filtered.Count < cells[nidx].Count)
                    {
                        cells[nidx] = filtered;
                        queue.Enqueue(nidx);
                    }
                }
            }
        }
        for (int i = 0; i < cells.Count; i++)
        {
            foreach (string tile in cells[i]) { solvedGrid.Add(tile); break; }
        }
        return true;
    }
}
