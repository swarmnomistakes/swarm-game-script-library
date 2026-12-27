// Swarm Game Script Library | BSP Dungeon Splitter (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use BspDungeon.cs alongside CorridorCarver.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System.Collections.Generic;
using UnityEngine;

public static class BspDungeon
{
    public static List<RectInt> GenerateRooms(int width, int height, int minSize = 8, int seed = 42)
    {
        var rng = new System.Random(seed);
        var leaves = new List<RectInt> { new RectInt(1, 1, Mathf.Max(4, width - 2), Mathf.Max(4, height - 2)) };
        int i = 0;
        while (i < leaves.Count)
        {
            var r = leaves[i];
            bool splitH = r.height > r.width;
            if (splitH && r.height >= minSize * 2)
            {
                int cut = rng.Next(minSize, r.height - minSize + 1);
                leaves[i] = new RectInt(r.x, r.y, r.width, cut);
                leaves.Add(new RectInt(r.x, r.y + cut, r.width, r.height - cut));
            }
            else if (!splitH && r.width >= minSize * 2)
            {
                int cut = rng.Next(minSize, r.width - minSize + 1);
                leaves[i] = new RectInt(r.x, r.y, cut, r.height);
                leaves.Add(new RectInt(r.x + cut, r.y, r.width - cut, r.height));
            }
            else i++;
        }
        return leaves;
    }
}
