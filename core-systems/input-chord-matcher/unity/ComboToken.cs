// Swarm Game Script Library | Chord Combo Matcher Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register chord or sequence definitions, record button presses via press(token, time), and read matched combo ids.
//   2. Zero external dependencies and zero network calls.

namespace SwarmGameScriptLibrary
{
    public sealed class ComboToken
    {
        public string Name { get; }
        public double Timestamp { get; }

        public ComboToken(string name, double timestamp)
        {
            Name = name ?? string.Empty;
            Timestamp = timestamp;
        }
    }
}
