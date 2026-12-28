# Swarm Game Script Library | Replay Playback Controller (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use playback_controller.py alongside timeline_bounds.py in your pygame project.
# 2. Run headless check: python3 playback_controller.py --smoke-test

import math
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
        max_frame = float(self.total_frames - 1)
        self._cursor = max(0.0, min(max_frame, self._cursor + float(dt) * float(fps) * float(self.speed)))
        self.current_frame = max(0, min(self.total_frames - 1, int(math.floor(self._cursor))))
        return self.current_frame


def _smoke_test():
    pc = PlaybackController(10)
    pc.step(1.0, fps=60.0)
    assert pc.current_frame == 9
    pc.speed = -1.0
    pc.step(1.0 / 60.0, fps=60.0)
    assert pc.current_frame == 8
    print("OK: PlaybackController smoke test passed")


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    _smoke_test()
