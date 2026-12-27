// Swarm Game Script Library | Cellular Automata Cave Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for CellularCave.cs.

public static class CaveRules
{
    public static int[,] SmoothPass(int[,] grid, int w, int h)
    {
        var next = new int[w, h];
        for (int y = 0; y < h; y++)
        {
            for (int x = 0; x < w; x++)
            {
                if (x == 0 || y == 0 || x == w - 1 || y == h - 1) { next[x, y] = 1; continue; }
                int walls = 0;
                for (int dy = -1; dy <= 1; dy++)
                    for (int dx = -1; dx <= 1; dx++)
                        if (dx != 0 || dy != 0) walls += grid[x + dx, y + dy];
                next[x, y] = walls >= 5 ? 1 : (walls <= 3 ? 0 : grid[x, y]);
            }
        }
        return next;
    }
}
