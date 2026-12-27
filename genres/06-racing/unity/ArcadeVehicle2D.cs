// Swarm Game Script Library | Arcade Vehicle Controller (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach ArcadeVehicle2D to a GameObject with Rigidbody2D (Gravity Scale 0).
//   2. Uses legacy Input Manager Vertical and Horizontal axes.

using UnityEngine;

[RequireComponent(typeof(Rigidbody2D))]
public class ArcadeVehicle2D : MonoBehaviour
{
    [SerializeField] private float maxSpeed = 12f;
    [SerializeField] private float acceleration = 10f;
    [SerializeField] private float brakeForce = 14f;
    [SerializeField] private float turnSpeed = 180f;
    [SerializeField] private float lateralGrip = 6f;

    private Rigidbody2D rb;
    private float currentSpeed = 0f;

    private void Awake() { rb = GetComponent<Rigidbody2D>(); rb.gravityScale = 0f; }

    private void FixedUpdate()
    {
        float throttle = Input.GetAxisRaw("Vertical");
        float steer = Input.GetAxisRaw("Horizontal");
        if (throttle > 0f) currentSpeed = Mathf.Min(maxSpeed, currentSpeed + throttle * acceleration * Time.fixedDeltaTime);
        else if (throttle < 0f) currentSpeed = Mathf.Max(-maxSpeed * 0.4f, currentSpeed + throttle * brakeForce * Time.fixedDeltaTime);
        else currentSpeed = Mathf.MoveTowards(currentSpeed, 0f, 5f * Time.fixedDeltaTime);
        float speedFactor = Mathf.Clamp01(Mathf.Abs(currentSpeed) / Mathf.Max(0.1f, maxSpeed * 0.35f));
        rb.MoveRotation(rb.rotation - steer * turnSpeed * speedFactor * (currentSpeed >= 0f ? 1f : -1f) * Time.fixedDeltaTime);
        rb.velocity = Vector2.Lerp(rb.velocity, (Vector2)transform.up * currentSpeed, Mathf.Clamp01(lateralGrip * Time.fixedDeltaTime));
    }
}
