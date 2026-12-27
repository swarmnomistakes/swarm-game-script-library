// Swarm Game Script Library | First Person Controller (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach FpsPlayerController to a GameObject with a CharacterController and child Camera.
//   2. Uses legacy Input Manager Horizontal, Vertical, Mouse X, Mouse Y, Jump, and LeftShift.

using UnityEngine;

[RequireComponent(typeof(CharacterController))]
public class FpsPlayerController : MonoBehaviour
{
    [SerializeField] private Transform cameraPivot;
    [SerializeField] private float walkSpeed = 6f;
    [SerializeField] private float sprintSpeed = 9.5f;
    [SerializeField] private float jumpHeight = 1.4f;
    [SerializeField] private float gravity = -19.6f;
    [SerializeField] private float mouseSensitivity = 2.2f;

    private CharacterController controller;
    private float verticalVelocity = 0f;
    private float pitch = 0f;

    private void Awake() { controller = GetComponent<CharacterController>(); }

    private void Update()
    {
        transform.Rotate(Vector3.up * (Input.GetAxis("Mouse X") * mouseSensitivity));
        pitch = Mathf.Clamp(pitch - Input.GetAxis("Mouse Y") * mouseSensitivity, -85f, 85f);
        if (cameraPivot != null) cameraPivot.localRotation = Quaternion.Euler(pitch, 0f, 0f);
        if (controller.isGrounded && verticalVelocity < 0f) verticalVelocity = -2f;
        if (controller.isGrounded && Input.GetButtonDown("Jump")) verticalVelocity = Mathf.Sqrt(jumpHeight * -2f * gravity);
        verticalVelocity += gravity * Time.deltaTime;
        Vector3 move = (transform.right * Input.GetAxisRaw("Horizontal") + transform.forward * Input.GetAxisRaw("Vertical")).normalized;
        float speed = Input.GetKey(KeyCode.LeftShift) ? sprintSpeed : walkSpeed;
        controller.Move((move * speed + Vector3.up * verticalVelocity) * Time.deltaTime);
    }
}
