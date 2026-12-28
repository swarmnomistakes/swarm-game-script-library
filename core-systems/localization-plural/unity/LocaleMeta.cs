// Swarm Game Script Library | Localization Plural Rules Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for PluralSelector.cs.

using System.Collections.Generic;

public static class LocaleMeta
{
    private static readonly HashSet<string> RtlLangs = new HashSet<string>
    {
        "ar", "he", "fa", "ur", "iw", "ps", "sd", "ug", "yi"
    };

    public static string NormalizeLocale(string localeCode)
    {
        return (localeCode ?? "").Trim().ToLowerInvariant().Replace("_", "-");
    }

    public static bool IsRtl(string localeCode)
    {
        string norm = NormalizeLocale(localeCode);
        if (string.IsNullOrEmpty(norm)) return false;
        int dash = norm.IndexOf('-');
        string primary = dash >= 0 ? norm.Substring(0, dash) : norm;
        return RtlLangs.Contains(primary);
    }
}
