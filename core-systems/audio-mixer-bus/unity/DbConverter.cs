// Swarm Game Script Library | Audio Mixer Bus and Ducking Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for MixerDucking.cs.

using System;

public static class DbConverter
{
    public static float LinearToDb(float linear)
    {
        return 20f * (float)Math.Log10(Math.Max(0.0001f, linear));
    }
    public static float DbToLinear(float db)
    {
        return (float)Math.Pow(10.0, db / 20.0);
    }
}
