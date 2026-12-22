import pygame, math
pygame.init()

from settings import *

window = pygame.display.set_mode(resolution)

class Holdable:
    def __init__(self, image, hand_length, offset_rotation=0, offset_angle=0):
        self.base_image = image
        self.hand_length = hand_length
        self.offset_angle = math.radians(offset_angle)
        self.offset_rotation = offset_rotation

        self.rotation = 0
        self.position = vec2(0,0)
        self.flipped = False

    def update(self, dt, holder_pos, aim_pos):
        angle = math.atan2(aim_pos.y - holder_pos.y, aim_pos.x - holder_pos.x) + self.offset_angle

        self.position = holder_pos + vec2(math.cos(angle), math.sin(angle))*self.hand_length
        self.rotation = math.degrees(math.atan2(aim_pos.y - holder_pos.y, aim_pos.x - holder_pos.x)) + self.offset_rotation


        self.flipped = abs(self.rotation) > 90

    def draw(self, window):
        self.image = pygame.transform.flip(self.base_image, 0, self.flipped)
        self.image = pygame.transform.rotate(self.image, -self.rotation)
        self.draw_rect = self.image.get_rect(center=self.position)

        window.blit(self.image, self.draw_rect)

class AK47(Holdable):
    def __init__(self, image, hand_length, offset_rotation=0, offset_angle=0):
        super().__init__(image, hand_length, offset_rotation, offset_angle)

        # self.bullet_offset = (18*scale, 9*scale)
        self.bullet_offset = (0,0)

        self.cooldown = Timer(1)
        self.can_shoot = True

    def update(self, dt, holder_pos, aim_pos):
        super().update(dt, holder_pos, aim_pos)
        if pygame.mouse.get_pressed()[0]:
            if self.can_shoot:
                self.shoot()
                self.can_shoot = False

        if not self.can_shoot:
            self.cooldown.update(dt)
            if self.cooldown.is_over():
                self.cooldown.reset()
                self.can_shoot = True

    def shoot(self):
        signals.append(f"B{int(self.bullet_offset[0]+self.position.x)}x{int(self.bullet_offset[1]+self.position.y)}x{float(self.rotation)}")

class Player:
    def __init__(self, pos, sm:SoundManager, am:AssetManager):
        self.position = pos
        self.sm = sm
        self.am = am

        self.base_image = self.am.get_asset("player")

        self.rect = self.base_image.get_rect(center=self.position)
        self.speed = 200
        self.direction = vec2(0,0)

        self.wobble_angle = 0
        self.wobble_speed = 360 * 1.8
        self.wobble_max = 15
        self.wobble_amount = 0

        self.do_wobble = False


        self.held_items = [AK47(self.am.get_asset("pistol"), 100, offset_rotation=0)]

    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.direction = vec2(0,0)

        self.do_wobble = False
        if keys[pygame.K_d]:
            self.direction.x = 1

        elif keys[pygame.K_a]:
            self.direction.x = -1

        if keys[pygame.K_w]:
            self.direction.y = -1
        elif keys[pygame.K_s]:
            self.direction.y = 1

        if self.direction.length():
            self.direction = self.direction.normalize()
            self.do_wobble = True


        self.velocity = self.direction*self.speed

        self.position += self.velocity * dt

        if self.do_wobble:
            self.wobble_angle += self.wobble_speed * dt
            self.wobble_angle %= 360
            self.wobble_amount = math.sin(math.radians(self.wobble_angle)) * self.wobble_max
        else:
            self.wobble_angle = 0
            self.wobble_amount = math.sin(math.radians(self.wobble_angle)) * self.wobble_max

        for item in self.held_items:
            item.update(dt, self.position, vec2(*pygame.mouse.get_pos()))
        

    def draw(self, window):
        self.image = pygame.transform.rotate(self.base_image, self.wobble_amount)
        self.draw_rect = self.image.get_rect(center=self.position)
        window.blit(self.image, self.draw_rect)

        for item in self.held_items:
            item.draw(window)

class Bullet:
    def __init__(self, image, position, direction):
        
        self.position = position
        self.speed = 900
        self.direction = vec2(1,0).rotate(direction)

        self.image = pygame.transform.rotate(image, -direction-90)

    def update(self, dt):
        self.position += self.speed * self.direction * dt

    def draw(self, window):
        self.rect = self.image.get_rect(center=self.position)
        window.blit(self.image, self.rect)

class Placeholder:
    def __init__(self, image, position):
        self.image = image 
        self.position = position

        self.rect = self.image.get_rect(center=self.position)

    def update(self, dt):
        pass

    def draw(self, window):
        window.blit(self.image, self.rect)

class Car:
    def __init__(self, sm, am:AssetManager):
        self.parts = [am.get_asset("car1"), am.get_asset("car2"), am.get_asset("car3"), am.get_asset("car4")]
        self.size = vec2(*self.parts[0].get_size())

        self.image = pygame.Surface(self.size*2)
        self.image.set_colorkey((0,0,0))
        self.image.blit(self.parts[0], (0,0))
        self.image.blit(self.parts[1], (self.size.x,0))
        self.image.blit(self.parts[3], self.size)
        self.image.blit(self.parts[2], (0,self.size.y))
        

    def update(self, dt):
        pass

    def draw(self, window):
        window.blit(self.image, resolution/2)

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

        self.entities = []

        self.player = Player(resolution/2, self.sound_manager, self.asset_manager)
        self.car = Car(self.sound_manager, self.asset_manager)

        self.entities.append(self.player)
        self.entities.append(Placeholder(self.asset_manager.get_asset("stones"), vec2(100,500)))
        self.entities.append(Placeholder(self.asset_manager.get_asset("plant"), vec2(500,300)))
        self.entities.append(Placeholder(self.asset_manager.get_asset("bush"), vec2(400,10)))
        self.entities.append(Placeholder(self.asset_manager.get_asset("bush"), vec2(600,500)))
        
        self.bullets = []

    def draw(self, window):
        window.fill("#84C669")
        for bullet in self.bullets:
            bullet.draw(window)

        for ent in self.entities:
            ent.draw(window)

    def update(self, dt):
        if not self.loaded_in:
            return

        for entry in signals:
            
            if entry.startswith("B"):
                string = entry[1:]
                details = tuple(map(lambda x: float(x), string.split("x")))
                self.bullets.append(Bullet(self.asset_manager.get_asset("bullet"), vec2(details[0], details[1]), details[2]))
                # print("added bullet")
                print(details)
        
            signals.remove(entry)

        for ent in self.entities:
            ent.update(dt)

        for bullet in self.bullets:
            bullet.update(dt)

    def handleEvent(self, event):
        if event.type == pygame.KEYDOWN:
            print("[Scene1] Keypress")
            if event.key == pygame.K_SPACE:
                self.sceneOver = True
                self.sceneOverData = "something"

    def load(self):
        self.loaded_in = True

    def unload(self):
        pass


if __name__ == "__main__":
    from game import SoundManager, AssetManager

    scene = Scene(SoundManager(), AssetManager())
    scene.load()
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