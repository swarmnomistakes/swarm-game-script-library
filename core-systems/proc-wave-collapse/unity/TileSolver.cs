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
}
