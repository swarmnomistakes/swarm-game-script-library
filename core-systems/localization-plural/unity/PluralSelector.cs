// Swarm Game Script Library | Localization Plural Rules (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use PluralSelector.cs alongside LocaleMeta.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

public static class PluralSelector
{
    public static string Pick(int count, string singular, string plural)
    {
        return count == 1 ? singular : plural;
    }
}
