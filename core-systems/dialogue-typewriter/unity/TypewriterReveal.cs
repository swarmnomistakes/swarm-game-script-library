// Swarm Game Script Library | Dialogue Typewriter Reveal (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use TypewriterReveal.cs alongside DialogueHistory.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using UnityEngine;

public class TypewriterReveal
{
    public string FullText { get; private set; }
    private float speed = 40f;
    private float progress = 0f;

    public void Start(string text, float charsPerSec)
    {
        FullText = text ?? "";
        speed = Mathf.Max(1f, charsPerSec);
        progress = 0f;
    }

    public string Tick(float deltaTime)
    {
        progress = Mathf.Min(FullText.Length, progress + speed * deltaTime);
        return FullText.Substring(0, (int)progress);
    }

    public bool IsDone() { return (int)progress >= FullText.Length; }
}
