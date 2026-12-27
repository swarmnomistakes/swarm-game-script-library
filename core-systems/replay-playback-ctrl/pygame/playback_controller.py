# Swarm Game Script Library | Replay Playback Controller (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use playback_controller.py alongside timeline_bounds.py in your pygame project.
# 2. Run headless check: python3 playback_controller.py --smoke-test

import sys


class PlaybackController:
    def __init__(self, total_frames):
        self.total_frames = max(0, int(total_frames))
        self.current_frame = 0
        self.speed = 1.0
        self.paused = False
        self._cursor = 0.0

    def seek(self, frame):
        if self.total_frames <= 0:
            self.current_frame = 0
        else:
            self.current_frame = max(0, min(self.total_frames - 1, int(frame)))
        self._cursor = float(self.current_frame)
        return self.current_frame

    def step(self, dt, fps=60.0):
        if self.paused or self.total_frames == 0:
            return self.current_frame
        self._cursor += float(dt) * float(fps) * float(self.speed)
        self.current_frame = max(0, min(self.total_frames - 1, int(self._cursor)))
        return self.current_frame


def _smoke_test():
    pc = PlaybackController(100)
    assert pc.seek(150) == 99
    assert pc.seek(10) == 10
    pc.speed = 2.0
    assert pc.step(0.1, 60.0) == 22
    print("OK: PlaybackController smoke test passed")


if __name__ == "__main__":
    if "--smoke-test" in sys.argv:
        _smoke_test()
