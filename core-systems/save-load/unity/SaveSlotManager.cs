// Swarm Game Script Library | Versioned Save Slot Manager (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach SaveSlotManager to a persistent GameObject in your bootstrap scene.
//   2. Call SaveSlot(1, payload) and LoadSlot(1) using SaveSlotPayload.

using System;
using System.Collections.Generic;
using System.IO;
using UnityEngine;

[Serializable]
public class SaveSlotPayload
{
    public string playerName = "Player";
    public int level = 1;
    public int score = 0;
    public float health = 100f;
    public float posX = 0f;
    public float posY = 0f;
    public float posZ = 0f;
}

[Serializable]
public class SaveSlotEnvelope
{
    public int schemaVersion = 1;
    public long savedUnixSeconds = 0;
    public SaveSlotPayload payload = new SaveSlotPayload();
}

public class SaveSlotManager : MonoBehaviour
{
    [SerializeField] private string folderName = "saves";
    [SerializeField] private int maxSlots = 3;
    [SerializeField] private int currentSchemaVersion = 1;
    [SerializeField] private bool keepBackup = true;

    public event Action<int> OnSlotSaved;
    public event Action<int, SaveSlotPayload> OnSlotLoaded;

    private string SaveDirectory
    {
        get { return Path.Combine(Application.persistentDataPath, folderName); }
    }

    public string GetSlotPath(int slotId)
    {
        return Path.Combine(SaveDirectory, "slot_" + slotId + ".json");
    }

    public bool IsValidSlot(int slotId)
    {
        return slotId >= 1 && slotId <= maxSlots;
    }

    public bool SlotExists(int slotId)
    {
        return IsValidSlot(slotId) && File.Exists(GetSlotPath(slotId));
    }

    public bool SaveSlot(int slotId, SaveSlotPayload payload)
    {
        if (!IsValidSlot(slotId) || payload == null) return false;
        Directory.CreateDirectory(SaveDirectory);
        string path = GetSlotPath(slotId);
        if (keepBackup && File.Exists(path)) File.Copy(path, path + ".bak", true);
        SaveSlotEnvelope envelope = new SaveSlotEnvelope();
        envelope.schemaVersion = currentSchemaVersion;
        envelope.savedUnixSeconds = DateTimeOffset.UtcNow.ToUnixTimeSeconds();
        envelope.payload = payload;
        File.WriteAllText(path, JsonUtility.ToJson(envelope, true));
        if (OnSlotSaved != null) OnSlotSaved(slotId);
        return true;
    }

    public SaveSlotPayload LoadSlot(int slotId)
    {
        if (!SlotExists(slotId)) return new SaveSlotPayload();
        SaveSlotEnvelope envelope = JsonUtility.FromJson<SaveSlotEnvelope>(File.ReadAllText(GetSlotPath(slotId)));
        if (envelope == null || envelope.schemaVersion != currentSchemaVersion || envelope.payload == null)
        {
            return new SaveSlotPayload();
        }
        if (OnSlotLoaded != null) OnSlotLoaded(slotId, envelope.payload);
        return envelope.payload;
    }

    public bool DeleteSlot(int slotId)
    {
        if (!SlotExists(slotId)) return false;
        File.Delete(GetSlotPath(slotId));
        return true;
    }

    public List<int> GetOccupiedSlots()
    {
        List<int> occupied = new List<int>();
        for (int i = 1; i <= maxSlots; i++)
        {
            if (SlotExists(i)) occupied.Add(i);
        }
        return occupied;
    }
}
