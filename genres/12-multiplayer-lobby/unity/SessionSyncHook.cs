// Swarm Game Script Library | Multiplayer Session Sync Hook (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach SessionSyncHook alongside LobbyStateManager.
//   2. Serializes sequenced session envelopes using Unity JsonUtility.

using System;
using UnityEngine;

[Serializable]
public class SessionPacketEnvelope
{
    public int sequence;
    public string packetType;
    public string payloadJson;
}

public class SessionSyncHook : MonoBehaviour
{
    private int lastSequence = 0;
    public event Action<string> OnOutboundPacket;
    public event Action<SessionPacketEnvelope> OnInboundPacket;

    public string EncodePacket(string packetType, string payloadJson)
    {
        lastSequence += 1;
        SessionPacketEnvelope env = new SessionPacketEnvelope();
        env.sequence = lastSequence; env.packetType = packetType; env.payloadJson = payloadJson;
        string raw = JsonUtility.ToJson(env);
        if (OnOutboundPacket != null) OnOutboundPacket(raw);
        return raw;
    }

    public SessionPacketEnvelope DecodePacket(string rawJson)
    {
        if (string.IsNullOrEmpty(rawJson)) return null;
        SessionPacketEnvelope env = JsonUtility.FromJson<SessionPacketEnvelope>(rawJson);
        if (env == null || env.sequence <= lastSequence) return null;
        lastSequence = env.sequence;
        if (OnInboundPacket != null) OnInboundPacket(env);
        return env;
    }
}
