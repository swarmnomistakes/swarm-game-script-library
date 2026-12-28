// Swarm Game Script Library | Replay Input Logger Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for InputRecorder.cs.

using System.Collections.Generic;

public static class InputRle
{
    public static List<(int Mask, int Count)> Encode(List<int> frames)
    {
        var outList = new List<(int, int)>();
        if (frames == null || frames.Count == 0) return outList;
        int cur = frames[0], run = 1;
        for (int i = 1; i < frames.Count; i++)
        {
            if (frames[i] == cur) run++;
            else { outList.Add((cur, run)); cur = frames[i]; run = 1; }
        }
        outList.Add((cur, run));
        return outList;
    }

    public static List<int> Decode(List<(int Mask, int Count)> runs)
    {
        var frames = new List<int>();
        if (runs == null) return frames;
        for (int i = 0; i < runs.Count; i++)
        {
            for (int c = 0; c < runs[i].Count; c++) frames.Add(runs[i].Mask);
        }
        return frames;
    }
}
