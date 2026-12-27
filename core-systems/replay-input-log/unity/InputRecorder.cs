// Swarm Game Script Library | Replay Input Logger (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use InputRecorder.cs alongside InputRle.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System.Collections.Generic;

public class InputRecorder
{
    private readonly List<int> _frames = new List<int>();
    public void Record(int mask) => _frames.Add(mask);
    public void Clear() => _frames.Clear();
    public List<(int Mask, int Count)> ExportRle() => InputRle.Encode(_frames);
}
