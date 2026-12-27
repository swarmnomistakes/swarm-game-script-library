// Swarm Game Script Library | Hitscan Weapon System (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach HitscanWeapon to the player camera or weapon GameObject.
//   2. Uses legacy Input.GetButton('Fire1') and KeyCode.R for firing and reloading.

using System;
using UnityEngine;

public class HitscanWeapon : MonoBehaviour
{
    [SerializeField] private Camera aimCamera;
    [SerializeField] private float damage = 25f;
    [SerializeField] private float maxRange = 120f;
    [SerializeField] private float fireInterval = 0.14f;
    [SerializeField] private int magazineSize = 30;
    [SerializeField] private float reloadTime = 1.4f;

    public event Action<int, int> OnAmmoChanged;
    public event Action<Vector3> OnShotFired;

    private int currentAmmo;
    private float nextFireTime = 0f;
    private float reloadTimer = 0f;

    private void Awake() { currentAmmo = magazineSize; }

    private void Update()
    {
        if (reloadTimer > 0f)
        {
            reloadTimer -= Time.deltaTime;
            if (reloadTimer <= 0f) { currentAmmo = magazineSize; if (OnAmmoChanged != null) OnAmmoChanged(currentAmmo, magazineSize); }
            return;
        }
        if (Input.GetKeyDown(KeyCode.R) && currentAmmo < magazineSize) { reloadTimer = reloadTime; return; }
        if (Input.GetButton("Fire1") && Time.time >= nextFireTime && currentAmmo > 0) Fire();
    }

    public void Fire()
    {
        nextFireTime = Time.time + fireInterval;
        currentAmmo -= 1;
        if (OnAmmoChanged != null) OnAmmoChanged(currentAmmo, magazineSize);
        Transform origin = aimCamera != null ? aimCamera.transform : transform;
        RaycastHit hit;
        Vector3 endPoint = origin.position + origin.forward * maxRange;
        if (Physics.Raycast(origin.position, origin.forward, out hit, maxRange))
        {
            endPoint = hit.point;
            hit.collider.SendMessage("ApplyDamage", damage, SendMessageOptions.DontRequireReceiver);
        }
        if (OnShotFired != null) OnShotFired(endPoint);
    }
}
