# Example file showing a basic pygame "game loop"
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, TITLE, BG, FPS, PLAYER_SPEED, SCALE, WEAPON_SCALE
from character import Character
from weapon import Weapon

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

# load weapon images
bow_image = pygame.image.load("assets/images/weapons/bow.png").convert_alpha()
bow_image = scale_img(bow_image, WEAPON_SCALE)

# load character images
mob_animations = []
mob_types =["elf","imp","skeleton","goblin","muddy","tiny_zombie", "big_demon"]

for mob in mob_types:
    animation_types = ["idle", "run"]
    animation_list = []
    for animation in animation_types:
        # reset temporar list of images
        temp_list = []
        for i in range(4):
            img = pygame.image.load(f"assets/images/characters/{mob}/{animation}/{i}.png").convert_alpha()
            img = scale_img(img, SCALE)
            temp_list.append(img)
            
        animation_list.append(temp_list)
    mob_animations.append(animation_list)

dx = 0
dy = 0


# create player
player = Character(100, 100, mob_animations, 0)

# create player's weapon
bow = Weapon(bow_image)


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

    # PLAYER MOVE
    player.move(dx, dy)

    #PLAYER UPDATE
    player.update()
    bow.update(player)

    # RENDER YOUR GAME HERE
    player.draw(screen)
    bow.draw(screen)

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(FPS)  # limits FPS to 60

pygame.quit()
