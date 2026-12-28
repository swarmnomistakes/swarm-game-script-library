// Swarm Game Script Library | Branching Dialogue Graph (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use DialogueRunner.cs alongside DialogueConditions.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System.Collections.Generic;

public class DialogueRunner
{
    public struct Choice
    {
        public string NextId;
        public string Label;
        public Dictionary<string, bool> Require;
    }

    public string CurrentId { get; private set; }
    private readonly Dictionary<string, string> lines = new Dictionary<string, string>();
    private readonly Dictionary<string, List<string>> nextMap = new Dictionary<string, List<string>>();
    private readonly Dictionary<string, List<Choice>> choiceMap = new Dictionary<string, List<Choice>>();

    public void AddNode(string id, string text, List<string> nextIds)
    {
        lines[id] = text;
        nextMap[id] = nextIds ?? new List<string>();
        List<Choice> built = new List<Choice>();
        for (int i = 0; i < nextMap[id].Count; i++)
        {
            built.Add(new Choice { NextId = nextMap[id][i], Label = nextMap[id][i], Require = null });
        }
        choiceMap[id] = built;
        if (string.IsNullOrEmpty(CurrentId)) CurrentId = id;
    }

    public void AddNodeChoices(string id, string text, List<Choice> choices)
    {
        lines[id] = text;
        choiceMap[id] = choices ?? new List<Choice>();
        List<string> ids = new List<string>();
        for (int i = 0; i < choiceMap[id].Count; i++) ids.Add(choiceMap[id][i].NextId);
        nextMap[id] = ids;
        if (string.IsNullOrEmpty(CurrentId)) CurrentId = id;
    }

    public List<Choice> AvailableChoices(Dictionary<string, bool> flags)
    {
        List<Choice> outChoices = new List<Choice>();
        List<Choice> all;
        if (string.IsNullOrEmpty(CurrentId) || !choiceMap.TryGetValue(CurrentId, out all)) return outChoices;
        for (int i = 0; i < all.Count; i++)
        {
            if (DialogueConditions.Matches(all[i].Require, flags)) outChoices.Add(all[i]);
        }
        return outChoices;
    }

    public string GetCurrentText() { string t; return lines.TryGetValue(CurrentId, out t) ? t : ""; }

    public bool GoTo(string nextId)
    {
        if (!lines.ContainsKey(nextId)) return false;
        CurrentId = nextId;
        return true;
    }
}
