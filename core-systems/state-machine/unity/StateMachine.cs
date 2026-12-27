// Swarm Game Script Library | Modular Finite State Machine (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach StateMachine to a character or GameManager GameObject.
//   2. Register states in Awake and call TransitionTo(stateName).

using System;
using System.Collections.Generic;
using UnityEngine;

public class StateMachine : MonoBehaviour
{
    private readonly Dictionary<string, IGameState> states = new Dictionary<string, IGameState>();
    private IGameState currentState;

    public event Action<string, string> OnStateChanged;
    public string CurrentStateName { get { return currentState != null ? currentState.Name : ""; } }

    public void RegisterState(IGameState state)
    {
        if (state != null && !string.IsNullOrEmpty(state.Name)) states[state.Name] = state;
    }

    public bool TransitionTo(string stateName)
    {
        IGameState nextState;
        if (!states.TryGetValue(stateName, out nextState)) return false;
        string prev = CurrentStateName;
        if (currentState != null) currentState.OnExit();
        currentState = nextState;
        currentState.OnEnter();
        if (OnStateChanged != null) OnStateChanged(prev, currentState.Name);
        return true;
    }

    private void Update() { if (currentState != null) currentState.OnUpdate(Time.deltaTime); }
    private void FixedUpdate() { if (currentState != null) currentState.OnFixedUpdate(Time.fixedDeltaTime); }
}
