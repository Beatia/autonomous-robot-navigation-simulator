import pygame
import math

class Robot:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.angle = 0
        self.speed = 2

    def move(self, target):
        target_x, target_y = target

        dx = target_x - self.x
        dy = target_y - self.y

        distance = math.hypot(dx, dy)

        if distance > 1:
            self.x += self.speed * dx / distance
            self.y += self.speed * dy / distance

    def draw(self, screen):
        pygame.draw.circle(screen, (0,0,255), (int(self.x), int(self.y)), 10)
        