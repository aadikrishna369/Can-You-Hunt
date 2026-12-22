import pygame
pygame.init()

from settings import *

from scene1 import Scene as Scene1
from scene2 import Scene as Scene2
from transitions import *

class TransitionManager:
    def __init__(self, in_bw_func=None):
        self.mode = "idle"

        self.ti_timer = Timer(0.5)
        self.to_timer = Timer(0.5)

        self.ti_render = sliding_bars
        self.to_render = growing_circle

        self.in_bw_func = in_bw_func
        self.trans_over_func = None

    def setTransitionInRender(self, func):
        self.ti_render = func

    def setTransitionOutRender(self, func):
        self.to_render = func

    def setTransitionInDuration(self, timer):
        self.ti_timer = Timer(timer)

    def setTransitionOutDuration(self, timer):
        self.to_timer = Timer(timer)

    def startTransitionIn(self):
        self.mode = "trans-in"

    def startTransitionOut(self):
        self.mode = "trans-out"

    def update(self, dt):
        if self.mode == "trans-in":
            self.ti_timer.update(dt)

            if self.ti_timer.is_over():
                self.ti_timer.reset()
                self.startTransitionOut()

                if self.in_bw_func:
                    self.in_bw_func()

        elif self.mode == "trans-out":
            self.to_timer.update(dt)

            if self.to_timer.is_over():
                self.to_timer.reset()
                self.mode = "idle"
                if self.trans_over_func:
                    self.trans_over_func()

    def draw(self, window):
        if self.mode == "trans-in":
            self.ti_render(window, self.ti_timer.get_factor(), resolution) ## add for more details
        elif self.mode == "trans-out":
            self.to_render(window, 1-self.to_timer.get_factor(), resolution) ## add for more details

class SoundManager:
    def __init__(self):
        self.sounds = {}

        self.load_sound("shoot", "assets/audio/shoot_sfx.mp3")

    def load_sound(self, name, path):
        sound = pygame.mixer.Sound(path)
        self.sounds[name] = sound

    def play_sound(self, name):
        if name in self.sounds:
            self.sounds[name].play()

    def stop_sound(self, name):
        if name in self.sounds:
            self.sounds[name].stop()

class AssetManager:
    def __init__(self):
        self.assets = {}

        self.load_image("player", "assets/images/tile_0120.png", scale)
        self.load_image("pistol", "assets/images/tile_0005.png", scale)
        self.load_image("sniper", "assets/images/tile_0013.png", scale)
        self.load_image("axe", "assets/images/tile_0009.png", scale)
        self.load_image("bullet", "assets/images/bullet2.png", scale*0.6)

        self.load_image("car1", "assets/images/car1.png", scale)
        self.load_image("car2", "assets/images/car2.png", scale)
        self.load_image("car3", "assets/images/car3.png", scale)
        self.load_image("car4", "assets/images/car4.png", scale)

        self.load_image("stones", "assets/images/tile_0089_2.png", scale)
        self.load_image("bush", "assets/images/tile_0039.png", scale)
        self.load_image("plant", "assets/images/tile_0030.png", scale)

    def load_font(self, name, path, size=18):
        asset = pygame.font.Font(path, size)
        self.assets[name] = asset

    def load_image(self, name, path, scale=1):
        asset = pygame.image.load(path)
        asset = pygame.transform.scale_by(asset, scale)
        self.assets[name] = asset

    def get_asset(self, name):
        return self.assets.get(name, None)

class Application:
    def __init__(self):
        self.running = True
        self.clock = pygame.time.Clock()
        self.dt = 0
        self.target_fps = 0

        self.sound_manager = SoundManager()
        self.asset_manager = AssetManager()

        self.transition_manager = TransitionManager()

        self.scenes = [Scene1,]

        self.currentScene = None
        self.currentSceneId = 0
        self.sceneOverData = None
        self.loadScene()

        self.transition_manager.startTransitionOut()
        self.transition_manager.in_bw_func = self.loadScene
        self.transition_manager.trans_over_func = self.transitionOver

        self.fps_font = pygame.font.SysFont("Helvetica", 15)

    def transitionOver(self):
        self.currentScene.loaded_in = True
        print("Scene loaded")

    def loadScene(self):
        print("should load now")
        print(self.currentSceneId)
        if self.currentScene is not None:
            self.currentScene.unload()

        scene_class = self.scenes[self.currentSceneId]
        self.currentScene = scene_class(self.sound_manager, self.asset_manager, self.sceneOverData)
        self.currentScene.load()

    def run(self, window):
        while self.running:
            self.dt = self.clock.tick(self.target_fps) / 1000

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                self.currentScene.handleEvent(event)

            ## updating 
            self.currentScene.update(self.dt)

            if self.currentScene.sceneOver and self.transition_manager.mode == "idle":
                # data inside self.currentScene.sceneOverData
                self.currentSceneId += 1
                self.currentSceneId %= len(self.scenes)
                self.sceneOverData = self.currentScene.sceneOverData
                
                self.transition_manager.startTransitionIn()

    
            self.transition_manager.update(self.dt)

            ## rendering 

            window.fill((0, 0, 0))
            self.currentScene.draw(window)


            self.transition_manager.draw(window)


            if display_fps:
                fps_surf = self.fps_font.render(f"FPS: {self.clock.get_fps():03.2f}", True, '#ffffff', None)
                fps_rect = fps_surf.get_rect(topleft=(10,10))
                window.blit(fps_surf, fps_rect)

            pygame.display.update()

        
        pygame.quit()


if __name__ == "__main__":
    window = pygame.display.set_mode(resolution)
    pygame.display.set_caption(title)
    app = Application()
    app.run(window)