// Swarm Game Script Library | Replay Playback Controller (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use PlaybackController.cs alongside TimelineBounds.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using UnityEngine;

public class PlaybackController
{
    public int TotalFrames { get; }
    public int CurrentFrame { get; private set; }
    public float Speed { get; set; } = 1f;
    public bool Paused { get; set; }
    private float _cursor;

    public PlaybackController(int totalFrames) { TotalFrames = Mathf.Max(0, totalFrames); }

    public int Seek(int frame)
    {
        CurrentFrame = TimelineBounds.ClampFrame(frame, TotalFrames);
        _cursor = CurrentFrame;
        return CurrentFrame;
    }

    public int Step(float dt, float fps = 60f)
    {
        if (Paused || TotalFrames == 0) return CurrentFrame;
        _cursor = Mathf.Clamp(_cursor + dt * fps * Speed, 0f, TotalFrames - 1);
        CurrentFrame = TimelineBounds.ClampFrame(Mathf.FloorToInt(_cursor), TotalFrames);
        return CurrentFrame;
    }
}
