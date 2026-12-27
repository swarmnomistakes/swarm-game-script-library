// Swarm Game Script Library | Replay Playback Controller Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for PlaybackController.cs.

using UnityEngine;

public static class TimelineBounds
{
    public static int ClampFrame(int frame, int total)
    {
        if (total <= 0) return 0;
        return Mathf.Clamp(frame, 0, total - 1);
    }
}
