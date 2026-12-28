// Swarm Game Script Library | Localization String Table Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for LocalizationTable.cs.

using System.Collections.Generic;
using System.Text.RegularExpressions;

public static class LocaleFormatter
{
    private static readonly Regex TokenRegex = new Regex(@"\{([^{}]+)\}");

    public static string Format(string template, Dictionary<string, string> vars)
    {
        string output = template ?? "";
        if (vars == null || vars.Count == 0) return output;
        return TokenRegex.Replace(output, m =>
        {
            string key = m.Groups[1].Value;
            string val;
            return vars.TryGetValue(key, out val) ? val : m.Value;
        });
    }
}
