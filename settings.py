import pygame
pygame.init()

vec2 = pygame.math.Vector2

def clamp(x, minx, maxx):
    if x < minx:
        return minx
    if x > maxx:
        return maxx
    return x

class Timer:
    def __init__(self, duration):
        self.duration = duration
        self.time_elapsed = 0
        self.finished = False



    def update(self, dt):
        if self.finished:
            return None
        
        self.time_elapsed += dt

        if self.time_elapsed >= self.duration:
            self.finished = True

    def get_factor(self):
        return clamp(self.time_elapsed/self.duration,0, 1)

    def is_over(self):
        return self.finished

    def reset(self):
        self.time_elapsed = 0
        self.finished = False




resolution = vec2(800, 600)
title = "Game game"
display_fps = True

pallete = ["#022B3A", "#1F7A8C", "#BFDBF7", "#E1E5F2"]
