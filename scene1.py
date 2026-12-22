import pygame
pygame.init()

from settings import *

window = pygame.display.set_mode(resolution)

class Scene:
    def __init__(self, sound_manager, asset_manager, last_scene_data=None):
        self.name = "Scene1"
        self.last_scene_data = last_scene_data

        print(f"[Scene1] Received data: {self.last_scene_data}")

        self.sound_manager = sound_manager
        self.asset_manager = asset_manager
        
        self.sceneOver = False
        self.sceneOverData = None

        self.loaded_in = False

    def draw(self, window):
        window.fill(pallete[0])

    def update(self, dt):
        if not self.loaded_in:
            return

    def handleEvent(self, event):
        if event.type == pygame.KEYDOWN:
            print("[Scene1] Keypress")
            if event.key == pygame.K_SPACE:
                self.sceneOver = True
                self.sceneOverData = "something"

    def load(self):
        pass

    def unload(self):
        pass


if __name__ == "__main__":
    from game import SoundManager, AssetManager

    scene = Scene(SoundManager(), AssetManager())

    clock = pygame.time.Clock()
    dt = 1/60
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        window.fill(pallete[0])
        scene.draw(window)
        dt = clock.tick(60) / 1000
        scene.update(dt)

        pygame.display.update()

    pygame.quit()