// Swarm Game Script Library | Multiplayer Session Sync Hook (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach SessionSyncHook alongside LobbyStateManager.
//   2. Call EncodePacket(packetType, payloadJson) and DecodePacket(rawJson).

using System;
using System.Collections.Generic;
using UnityEngine;

[Serializable]
public class SessionPacketEnvelope
{
    public int sequence;
    public string senderId;
    public string packetType;
    public string payloadJson;
}

public class SessionSyncHook : MonoBehaviour
{
    [SerializeField] private string localSenderId = "local";
    [NonSerialized] private string generatedSenderId;
    private int outboundSequence = 0;
    private readonly Dictionary<string, int> inboundSequences = new Dictionary<string, int>();
    public event Action<string> OnOutboundPacket;
    public event Action<SessionPacketEnvelope> OnInboundPacket;

    public string EncodePacket(string packetType, string payloadJson, string senderOverride = null)
    {
        outboundSequence += 1;
        SessionPacketEnvelope env = new SessionPacketEnvelope();
        env.sequence = outboundSequence;
        if (string.IsNullOrEmpty(generatedSenderId))
            generatedSenderId = Guid.NewGuid().ToString("N");
        string ownId = (string.IsNullOrEmpty(localSenderId) || localSenderId == "local") ? generatedSenderId : localSenderId;
        env.senderId = string.IsNullOrEmpty(senderOverride) ? ownId : senderOverride;
        env.packetType = packetType;
        env.payloadJson = payloadJson;
        string raw = JsonUtility.ToJson(env);
        if (OnOutboundPacket != null) OnOutboundPacket(raw);
        return raw;
    }

    public SessionPacketEnvelope DecodePacket(string rawJson, string senderOverride = null)
    {
        if (string.IsNullOrEmpty(rawJson)) return null;
        SessionPacketEnvelope env = null;
        try { env = JsonUtility.FromJson<SessionPacketEnvelope>(rawJson); }
        catch { return null; }
        if (env == null || env.sequence <= 0) return null;
        string sid = !string.IsNullOrEmpty(senderOverride)
            ? senderOverride
            : (!string.IsNullOrEmpty(env.senderId) ? env.senderId : "default");
        int prevSeq = 0;
        inboundSequences.TryGetValue(sid, out prevSeq);
        if (env.sequence <= prevSeq) return null;
        inboundSequences[sid] = env.sequence;
        if (OnInboundPacket != null) OnInboundPacket(env);
        return env;
    }
}
