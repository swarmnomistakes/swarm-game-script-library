// Swarm Game Script Library | RTS Unit Selection and Commands (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach RtsSelectionController to a manager GameObject and tag units with 'Unit'.
//   2. Uses legacy Input.GetMouseButtonDown/Up for left box select and right click move.

using System;
using System.Collections.Generic;
using UnityEngine;

public class RtsSelectionController : MonoBehaviour
{
    [SerializeField] private Camera mainCamera;
    [SerializeField] private string unitTag = "Unit";

    public event Action<List<GameObject>> OnSelectionChanged;
    public event Action<List<GameObject>, Vector3> OnMoveCommand;

    private readonly List<GameObject> selected = new List<GameObject>();
    private Vector3 dragStartScreen;
    private bool isDragging = false;

    private void Update()
    {
        Camera cam = mainCamera != null ? mainCamera : Camera.main;
        if (cam == null) return;
        if (Input.GetMouseButtonDown(0)) { isDragging = true; dragStartScreen = Input.mousePosition; }
        else if (Input.GetMouseButtonUp(0) && isDragging) { isDragging = false; SelectInScreenRect(cam, dragStartScreen, Input.mousePosition); }
        else if (Input.GetMouseButtonDown(1) && selected.Count > 0)
        {
            RaycastHit hit;
            if (Physics.Raycast(cam.ScreenPointToRay(Input.mousePosition), out hit, 200f))
            {
                for (int i = 0; i < selected.Count; i++)
                {
                    if (selected[i] != null) selected[i].SendMessage("SetMoveTarget", hit.point, SendMessageOptions.DontRequireReceiver);
                }
                if (OnMoveCommand != null) OnMoveCommand(selected, hit.point);
            }
        }
    }

    private void SelectInScreenRect(Camera cam, Vector3 start, Vector3 end)
    {
        selected.Clear();
        float minX = Mathf.Min(start.x, end.x) - 8f; float maxX = Mathf.Max(start.x, end.x) + 8f;
        float minY = Mathf.Min(start.y, end.y) - 8f; float maxY = Mathf.Max(start.y, end.y) + 8f;
        GameObject[] units = GameObject.FindGameObjectsWithTag(unitTag);
        for (int i = 0; i < units.Length; i++)
        {
            Vector3 sp = cam.WorldToScreenPoint(units[i].transform.position);
            if (sp.z > 0f && sp.x >= minX && sp.x <= maxX && sp.y >= minY && sp.y <= maxY) selected.Add(units[i]);
        }
        if (OnSelectionChanged != null) OnSelectionChanged(selected);
    }
}
