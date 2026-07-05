import pygame
import random
pygame.init()
screen=pygame.display.set_mode((500,700))
change=pygame.USEREVENT+1
pygame.time.set_timer(change,2000)
color1=(255,0,0)
color2=(0,0,255)
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==change:
            color1=(
                random.randint(0,255),
                random.randint(0,255),
                random.randint(0,255)
            )
            color2=(
                random.randint(0,255),
                random.randint(0,255),
                random.randint(0,255)
            )
    screen.fill((255,255,255))
    pygame.draw.rect(screen,color1(100,150,80,80))
    pygame.draw.rect(screen,color1(100,150,80,80))
pygame.quit()