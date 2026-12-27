// Swarm Game Script Library | Finite State Machine Base State (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Subclass GameStateBase for each character or game flow state.
//   2. Register instances with StateMachine.RegisterState().

public interface IGameState
{
    string Name { get; }
    void OnEnter();
    void OnUpdate(float deltaTime);
    void OnFixedUpdate(float fixedDeltaTime);
    void OnExit();
}

public abstract class GameStateBase : IGameState
{
    public abstract string Name { get; }
    public virtual void OnEnter() { }
    public virtual void OnUpdate(float deltaTime) { }
    public virtual void OnFixedUpdate(float fixedDeltaTime) { }
    public virtual void OnExit() { }
}
