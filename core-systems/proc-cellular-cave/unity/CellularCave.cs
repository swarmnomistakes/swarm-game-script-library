// Swarm Game Script Library | Cellular Automata Cave (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use CellularCave.cs alongside CaveRules.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

public static class CellularCave
{
    public static int[,] Generate(int w, int h, float fill = 0.45f, int steps = 4, int seed = 13)
    {
        var rng = new System.Random(seed);
        var grid = new int[w, h];
        for (int y = 0; y < h; y++)
            for (int x = 0; x < w; x++)
                grid[x, y] = (x == 0 || y == 0 || x == w - 1 || y == h - 1 || rng.NextDouble() < fill) ? 1 : 0;
        for (int s = 0; s < steps; s++) grid = CaveRules.SmoothPass(grid, w, h);
        return grid;
    }
}
