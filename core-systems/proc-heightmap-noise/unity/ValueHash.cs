// Swarm Game Script Library | Seeded Heightmap Noise Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for HeightmapNoise.cs.

using UnityEngine;

public static class ValueHash
{
    public static float Lattice(int ix, int iy, int seed)
    {
        unchecked
        {
            uint h = (uint)(ix * 374761393 + iy * 668265263 + seed * 1442695041);
            h = (h ^ (h >> 13)) * 1274126177u;
            return (h & 0x7fffffffu) / 2147483647f;
        }
    }

    public static float Sample2D(float x, float y, int seed)
    {
        int ix = Mathf.FloorToInt(x), iy = Mathf.FloorToInt(y);
        float fx = x - ix, fy = y - iy;
        float u = fx * fx * (3f - 2f * fx);
        float v = fy * fy * (3f - 2f * fy);
        float a = Mathf.Lerp(Lattice(ix, iy, seed), Lattice(ix + 1, iy, seed), u);
        float b = Mathf.Lerp(Lattice(ix, iy + 1, seed), Lattice(ix + 1, iy + 1, seed), u);
        return Mathf.Lerp(a, b, v);
    }
}
