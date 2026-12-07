# Example file showing a basic pygame "game loop"
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, TITLE, BG, FPS, PLAYER_SPEED, SCALE
from character import Character

# pygame setup
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(TITLE)
# create clock for maintaining frame rate
clock = pygame.time.Clock()
running = True

moving_left = False
moving_right = False
moving_up = False
moving_down = False

#helped function to scale image
def scale_img(image, scale):
    w = image.get_width() * scale
    h = image.get_height() * scale
    return pygame.transform.scale(image, (w, h))

animation_list = []
for i in range(4):
    pass

player_image = pygame.image.load(
    "assets/images/characters/elf/idle/0.png"
).convert_alpha()
player_image = scale_img(player_image, SCALE)

dx = 0
dy = 0

# create player
player = Character(100, 100, player_image)

while running:
    if moving_right == True:
        dx = PLAYER_SPEED
    if moving_left == True:
        dx = -PLAYER_SPEED
    if moving_up == True:
        dy = -PLAYER_SPEED
    if moving_down == True:
        dy = PLAYER_SPEED

    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                moving_down = True
            if event.key == pygame.K_UP:
                moving_up = True
            if event.key == pygame.K_RIGHT:
                moving_right = True
            if event.key == pygame.K_LEFT:
                moving_left = True

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_DOWN:
                moving_down = False
            if event.key == pygame.K_UP:
                moving_up = False
            if event.key == pygame.K_RIGHT:
                moving_right = False
            if event.key == pygame.K_LEFT:
                moving_left = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill(BG)

    # UPDATE PLAYER
    player.move(dx, dy)

    # RENDER YOUR GAME HERE
    player.draw(screen)

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(FPS)  # limits FPS to 60

pygame.quit()
