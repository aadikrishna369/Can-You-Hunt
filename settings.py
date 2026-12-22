import pygame, math, random
pygame.init()

vec2 = pygame.math.Vector2

def clamp(x, minx, maxx):
    if x < minx:
        return minx
    if x > maxx:
        return maxx
    return x

def gray(x):
    return int(clamp(x, 0, 255)), int(clamp(x, 0, 255)), int(clamp(x, 0, 255))

def genRandomVec(mag=1,start_angle=0, end_angle=360):
    v = vec2(1,0)
    theta = start_angle + (start_angle-end_angle)*random.randint(0,100)/100
    return v.rotate(theta)*mag

def getMousePos():
    return vec2(*pygame.mouse.get_pos())

def lerpColor(ci, cf, t):
    c = [0,0,0]
    for i in range(3):
        c[i] = ci[i] + (ci[i]-cf[i])*t
        c[i] = int(clamp(c[i], 0, 255))
    return c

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

signals = []
scale = 5
resolution = vec2(800, 600)
title = "Game game"
display_fps = True

pallete = ["#022B3A", "#1F7A8C", "#BFDBF7", "#E1E5F2"]
