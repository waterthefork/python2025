import pygame
import random 
import time 
import math
pygame.init()

width , height = 800 , 600

print(width , type(width))

win = pygame.display.set_mode((width,height))
pygame.display.set_caption("Aim Trainer")

def main():
    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break

if __name__ == main:
    main()