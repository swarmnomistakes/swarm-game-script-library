// Swarm Game Script Library | Localization Plural Rules Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for PluralSelector.cs.

public static class LocaleMeta
{
    public static bool IsRtl(string localeCode)
    {
        string n = (localeCode ?? "").ToLowerInvariant().Replace("_", "-");
        return n.StartsWith("ar") || n.StartsWith("he") || n.StartsWith("fa") || n.StartsWith("ur");
    }
}
