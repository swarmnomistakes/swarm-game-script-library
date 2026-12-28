// Swarm Game Script Library | Chord Combo Matcher Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register chords with RegisterChord(id, tokens, window, cooldownSec) or sequences with RegisterSequence(id, tokens, window, cooldownSec), then record button presses via Press(token, timestamp) and read matched combo ids. Returns an array containing the longest matched combo id, or an empty array when nothing matches.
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
