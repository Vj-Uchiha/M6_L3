# Building a Sprite that moves randmomly around the screen and changes the background color

import pygame
import random

# Initialize Pygame
pygame.init()

# Make custom user events
CHANGE_SPRITE_COLOR = pygame.USEREVENT + 1
CHANGE_BACKGROUND_COLOR = pygame.USEREVENT + 2

# Backround colors
BLUE = pygame.Color('blue')
RED = pygame.Color('red')
GREEN = pygame.Color('green')

# Sprite Colors
YELLOW = pygame.Color('yellow')
BLACK = pygame.Color('black')
PURPLE = pygame.Color('purple')

# Create a Sprite class
class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1, 1]), random.choice([-1, 1])]

    def update(self):
        # Move the sprite
        self.rect.move_ip(self.velocity)
        boundary_hit = False

        # Bounce off the edges of the screen
        if self.rect.left < 0 or self.rect.right > 800:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True
        if self.rect.top < 0 or self.rect.bottom > 600:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True
        if boundary_hit:
            pygame.event.post(pygame.event.Event(CHANGE_BACKGROUND_COLOR))
            pygame.event.post(pygame.event.Event(CHANGE_SPRITE_COLOR))

    def change_color(self):
        self.image.fill(random.choice([YELLOW, BLACK, PURPLE]))

def background_color():
    global bg_color
    bg_color = random.choice([BLUE, RED, GREEN])

all_sprites = pygame.sprite.Group()
sp1 = Sprite(YELLOW, 50, 50)
sp1.rect.x = random.randint(0, 480)
sp1.rect.y = random.randint(0, 370)
all_sprites.add(sp1)

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Random Sprite Movement")
screen.fill(RED)

done=False
clock = pygame.time.Clock()

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done=True
        elif event.type == CHANGE_BACKGROUND_COLOR:
            background_color()
        elif event.type == CHANGE_SPRITE_COLOR:
            sp1.change_color()

    all_sprites.update()
    all_sprites.draw(screen)
    pygame.display.flip()
    clock.tick(240)

pygame.quit()