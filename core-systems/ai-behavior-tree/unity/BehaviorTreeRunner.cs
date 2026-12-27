// Swarm Game Script Library | Behavior Tree Runner (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use BehaviorTreeRunner.cs alongside AiBlackboard.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System;
using System.Collections.Generic;

public enum BtStatus { Success, Failure, Running }

public static class BehaviorTreeRunner
{
    public static BtStatus RunSequence(List<Func<AiBlackboard, BtStatus>> steps, AiBlackboard bb)
    {
        for (int i = 0; i < steps.Count; i++)
        {
            BtStatus res = steps[i](bb);
            if (res != BtStatus.Success) return res;
        }
        return BtStatus.Success;
    }

    public static BtStatus RunSelector(List<Func<AiBlackboard, BtStatus>> steps, AiBlackboard bb)
    {
        for (int i = 0; i < steps.Count; i++)
        {
            BtStatus res = steps[i](bb);
            if (res != BtStatus.Failure) return res;
        }
        return BtStatus.Failure;
    }

    public static BtStatus Invert(BtStatus status)
    {
        if (status == BtStatus.Success) return BtStatus.Failure;
        if (status == BtStatus.Failure) return BtStatus.Success;
        return BtStatus.Running;
    }
}
