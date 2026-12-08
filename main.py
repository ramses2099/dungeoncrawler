# Example file showing a basic pygame "game loop"
import pygame as pg
from constants import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    TITLE,
    BG,
    FPS,
    PLAYER_SPEED,
    SCALE,
    WEAPON_SCALE,
)
from character import Character
from weapon import Weapon

# pygame setup
pg.init()
screen: pg.Surface = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pg.display.set_caption(TITLE)
# create clock for maintaining frame rate
clock = pg.time.Clock()
running: bool = True

moving_left: bool = False
moving_right: bool = False
moving_up: bool = False
moving_down: bool = False


# helped function to scale image
def scale_img(image: pg.Surface, scale: int) -> pg.Surface:
    w = image.get_width() * scale
    h = image.get_height() * scale
    return pg.transform.scale(image, (w, h))


# load weapon images
bow_image = pg.image.load("assets/images/weapons/bow.png").convert_alpha()
bow_image = scale_img(bow_image, WEAPON_SCALE)

# load character images
mob_animations: list = []
mob_types: list = [
    "elf",
    "imp",
    "skeleton",
    "goblin",
    "muddy",
    "tiny_zombie",
    "big_demon",
]

for mob in mob_types:
    animation_types: list = ["idle", "run"]
    animation_list: list = []
    for animation in animation_types:
        # reset temporar list of images
        temp_list: list = []
        for i in range(4):
            img = pg.image.load(
                f"assets/images/characters/{mob}/{animation}/{i}.png"
            ).convert_alpha()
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
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_DOWN:
                moving_down = True
            if event.key == pg.K_UP:
                moving_up = True
            if event.key == pg.K_RIGHT:
                moving_right = True
            if event.key == pg.K_LEFT:
                moving_left = True

        if event.type == pg.KEYUP:
            if event.key == pg.K_DOWN:
                moving_down = False
            if event.key == pg.K_UP:
                moving_up = False
            if event.key == pg.K_RIGHT:
                moving_right = False
            if event.key == pg.K_LEFT:
                moving_left = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill(BG)

    # PLAYER MOVE
    player.move(dx, dy)

    # PLAYER UPDATE
    player.update()
    bow.update(player)

    # RENDER YOUR GAME HERE
    player.draw(screen)
    bow.draw(screen)

    # flip() the display to put your work on screen
    pg.display.flip()

    clock.tick(FPS)  # limits FPS to 60

pg.quit()
