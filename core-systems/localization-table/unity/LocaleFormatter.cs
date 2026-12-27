// Swarm Game Script Library | Localization String Table Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for LocalizationTable.cs.

using System.Collections.Generic;

public static class LocaleFormatter
{
    public static string Format(string template, Dictionary<string, string> vars)
    {
        string output = template ?? "";
        if (vars == null) return output;
        foreach (KeyValuePair<string, string> kv in vars)
        {
            output = output.Replace("{" + kv.Key + "}", kv.Value);
        }
        return output;
    }
}
