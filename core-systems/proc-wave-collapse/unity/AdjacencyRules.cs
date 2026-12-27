// Swarm Game Script Library | Adjacency Tile Solver Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for TileSolver.cs.

using System.Collections.Generic;

public static class AdjacencyRules
{
    public static HashSet<string> IntersectAllowed(HashSet<string> cellOpts, HashSet<string> neighborAllowed)
    {
        var result = new HashSet<string>(cellOpts);
        result.IntersectWith(neighborAllowed);
        return result;
    }
}
