// Swarm Game Script Library | Localization String Table (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use LocalizationTable.cs alongside LocaleFormatter.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System.Collections.Generic;

public class LocalizationTable
{
    public string ActiveLocale = "en";
    public string FallbackLocale = "en";
    private readonly Dictionary<string, Dictionary<string, string>> tables = new Dictionary<string, Dictionary<string, string>>();

    public void Register(string locale, Dictionary<string, string> entries)
    {
        tables[locale] = new Dictionary<string, string>(entries);
    }

    public string Translate(string key, Dictionary<string, string> vars)
    {
        string tpl = key;
        Dictionary<string, string> map;
        if (tables.TryGetValue(ActiveLocale, out map) && map.ContainsKey(key)) tpl = map[key];
        else if (tables.TryGetValue(FallbackLocale, out map) && map.ContainsKey(key)) tpl = map[key];
        return LocaleFormatter.Format(tpl, vars);
    }
}
