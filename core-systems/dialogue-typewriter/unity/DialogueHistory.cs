// Swarm Game Script Library | Dialogue Typewriter Reveal Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for TypewriterReveal.cs.

using System.Collections.Generic;

public class DialogueHistory
{
    public int maxEntries = 50;
    private readonly List<string> lines = new List<string>();

    public void Record(string speaker, string text)
    {
        lines.Add(speaker + ": " + text);
        if (lines.Count > maxEntries) lines.RemoveAt(0);
    }

    public List<string> GetAll() { return new List<string>(lines); }
}
