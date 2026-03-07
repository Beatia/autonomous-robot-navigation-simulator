import pygame
import random

class Environment:

    def __init__(self, width, height, num_obstacles=15):
        self.width = width
        self.height = height
        self.obstacles = []

        for _ in range(num_obstacles):
            x = random.randint(100, width-100)
            y = random.randint(100, height-100)

            self.obstacles.append((x,y))

    def draw(self, screen):

        for obs in self.obstacles:
            pygame.draw.rect(screen, (255,0,0), (obs[0], obs[1], 30,30))