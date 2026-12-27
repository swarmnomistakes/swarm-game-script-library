# Swarm Game Script Library | Pygame Mixer Audio Manager (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import AudioManager in your Pygame project and call register_sound('jump', 'jump.wav').
#   2. Headless check: SDL_VIDEODRIVER=dummy python audio_manager.py --smoke-test.

import argparse
from typing import Dict, Optional


class AudioManager:
    def __init__(self, master_volume: float = 0.85, sfx_volume: float = 0.9, music_volume: float = 0.6) -> None:
        self.master_volume = max(0.0, min(1.0, float(master_volume)))
        self.sfx_volume = max(0.0, min(1.0, float(sfx_volume)))
        self.music_volume = max(0.0, min(1.0, float(music_volume)))
        self.muted = False
        self._sounds: Dict[str, object] = {}
        self._mixer_ready = False

    def init_mixer(self) -> bool:
        try:
            import pygame
            if not pygame.mixer.get_init():
                pygame.mixer.init()
            self._mixer_ready = True
            self.apply_volumes()
        except Exception:
            self._mixer_ready = False
        return self._mixer_ready

    def register_sound(self, key: str, filepath: str) -> bool:
        if not self._mixer_ready:
            return False
        import pygame
        snd = pygame.mixer.Sound(filepath)
        snd.set_volume(self.effective_sfx_volume())
        self._sounds[key] = snd
        return True

    def effective_sfx_volume(self) -> float:
        return 0.0 if self.muted else self.master_volume * self.sfx_volume

    def effective_music_volume(self) -> float:
        return 0.0 if self.muted else self.master_volume * self.music_volume

    def play_sfx(self, key: str) -> bool:
        if self.muted or key not in self._sounds:
            return False
        snd = self._sounds[key]
        snd.set_volume(self.effective_sfx_volume())
        snd.play()
        return True

    def set_muted(self, muted: bool) -> None:
        self.muted = bool(muted)
        self.apply_volumes()

    def set_volumes(self, master: Optional[float] = None, sfx: Optional[float] = None, music: Optional[float] = None) -> None:
        if master is not None:
            self.master_volume = max(0.0, min(1.0, float(master)))
        if sfx is not None:
            self.sfx_volume = max(0.0, min(1.0, float(sfx)))
        if music is not None:
            self.music_volume = max(0.0, min(1.0, float(music)))
        self.apply_volumes()

    def apply_volumes(self) -> None:
        sfx_vol = self.effective_sfx_volume()
        for snd in self._sounds.values():
            if hasattr(snd, "set_volume"):
                snd.set_volume(sfx_vol)
        if self._mixer_ready:
            import pygame
            pygame.mixer.music.set_volume(self.effective_music_volume())


def run_smoke_test() -> None:
    mgr = AudioManager(master_volume=0.5, sfx_volume=0.8, music_volume=0.6)
    assert abs(mgr.effective_sfx_volume() - 0.4) < 1e-6
    mgr.set_muted(True)
    assert mgr.effective_sfx_volume() == 0.0
    mgr.set_muted(False)
    mgr.set_volumes(master=1.0, sfx=0.5)
    assert abs(mgr.effective_sfx_volume() - 0.5) < 1e-6
    print("OK: audio_manager")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
