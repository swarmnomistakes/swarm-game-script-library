// Swarm Game Script Library | Unified Input Action Router (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach InputRouter to a persistent GameObject.
//   2. Uses legacy Input Manager Horizontal and Vertical axes plus rebindable KeyCode map.

using System.Collections.Generic;
using UnityEngine;

public class InputRouter : MonoBehaviour
{
    [SerializeField] private float deadzone = 0.15f;
    [SerializeField] private float defaultBufferSeconds = 0.14f;

    private readonly Dictionary<string, KeyCode> bindings = new Dictionary<string, KeyCode>();
    private readonly Dictionary<string, float> bufferedActions = new Dictionary<string, float>();
    private readonly List<string> expiredKeys = new List<string>();

    private void Awake()
    {
        bindings["jump"] = KeyCode.Space;
        bindings["fire"] = KeyCode.J;
        bindings["interact"] = KeyCode.E;
        bindings["pause"] = KeyCode.Escape;
    }

    private void Update()
    {
        foreach (KeyValuePair<string, KeyCode> pair in bindings)
        {
            if (Input.GetKeyDown(pair.Value)) bufferedActions[pair.Key] = defaultBufferSeconds;
        }
        expiredKeys.Clear();
        List<string> activeKeys = new List<string>(bufferedActions.Keys);
        for (int i = 0; i < activeKeys.Count; i++)
        {
            string key = activeKeys[i];
            float remaining = bufferedActions[key] - Time.unscaledDeltaTime;
            if (remaining <= 0f) expiredKeys.Add(key);
            else bufferedActions[key] = remaining;
        }
        for (int i = 0; i < expiredKeys.Count; i++) bufferedActions.Remove(expiredKeys[i]);
    }

    public Vector2 GetMoveVector()
    {
        Vector2 v = new Vector2(Input.GetAxisRaw("Horizontal"), Input.GetAxisRaw("Vertical"));
        return v.magnitude < deadzone ? Vector2.zero : Vector2.ClampMagnitude(v, 1f);
    }

    public void Rebind(string actionName, KeyCode newKey) { bindings[actionName] = newKey; }

    public bool IsActionHeld(string actionName)
    {
        KeyCode code;
        return bindings.TryGetValue(actionName, out code) && Input.GetKey(code);
    }

    public bool ConsumeBufferedAction(string actionName)
    {
        if (bufferedActions.ContainsKey(actionName)) { bufferedActions.Remove(actionName); return true; }
        return false;
    }
}
