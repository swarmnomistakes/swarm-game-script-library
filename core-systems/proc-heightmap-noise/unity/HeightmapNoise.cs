// Swarm Game Script Library | Seeded Heightmap Noise (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use HeightmapNoise.cs alongside ValueHash.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

public static class HeightmapNoise
{
    public static float Fbm(float x, float y, int octaves = 4, int seed = 1)
    {
        float total = 0f, amp = 0.5f, freq = 1f, norm = 0f;
        for (int i = 0; i < octaves; i++)
        {
            total += ValueHash.Sample2D(x * freq, y * freq, seed) * amp;
            norm += amp;
            amp *= 0.5f;
            freq *= 2f;
        }
        return total / (norm > 0.0001f ? norm : 1f);
    }
}
