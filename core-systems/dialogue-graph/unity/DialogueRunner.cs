// Swarm Game Script Library | Branching Dialogue Graph (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use DialogueRunner.cs alongside DialogueConditions.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System.Collections.Generic;

public class DialogueRunner
{
    public string CurrentId { get; private set; }
    private readonly Dictionary<string, string> lines = new Dictionary<string, string>();
    private readonly Dictionary<string, List<string>> nextMap = new Dictionary<string, List<string>>();

    public void AddNode(string id, string text, List<string> nextIds)
    {
        lines[id] = text;
        nextMap[id] = nextIds ?? new List<string>();
        if (string.IsNullOrEmpty(CurrentId)) CurrentId = id;
    }

    public string GetCurrentText() { string t; return lines.TryGetValue(CurrentId, out t) ? t : ""; }
    public bool GoTo(string id) { if (!lines.ContainsKey(id)) return false; CurrentId = id; return true; }
}
