import pygame
from robot import Robot
from environment import Environment

WIDTH = 800
HEIGHT = 600

pygame.init()

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Autonomous Robot Navigation Simulator")

robot = Robot(50,50)

env = Environment(WIDTH,HEIGHT)

goal = (700,500)

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    screen.fill((255,255,255))

    robot.move(goal)

    robot.draw(screen)

    env.draw(screen)

    pygame.draw.circle(screen,(0,255,0),goal,10)

    pygame.display.update()

pygame.quit()