// Swarm Game Script Library | AI Vision Cone and Threat Memory Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for VisionCone.cs.

using System.Collections.Generic;

public class ThreatMemory
{
    private readonly Dictionary<string, float> scores = new Dictionary<string, float>();

    public void AddThreat(string actorId, float amount)
    {
        float cur = 0f;
        scores.TryGetValue(actorId, out cur);
        scores[actorId] = cur + (amount > 0f ? amount : 0f);
    }

    public void Decay(float dt, float rate = 5f)
    {
        List<string> keys = new List<string>(scores.Keys);
        for (int i = 0; i < keys.Count; i++)
        {
            string k = keys[i];
            float next = scores[k] - rate * dt;
            if (next <= 0f) scores.Remove(k);
            else scores[k] = next;
        }
    }

    public string TopThreat()
    {
        string best = "";
        float bestVal = 0f;
        foreach (KeyValuePair<string, float> kv in scores)
        {
            if (kv.Value > bestVal) { bestVal = kv.Value; best = kv.Key; }
        }
        return best;
    }
}
