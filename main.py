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
    RED,
    ITEM_SCALE,
)
from character import Character
from weapon import Weapon
from damagetext import DamageText

# pygame setup
pg.init()
screen: pg.Surface = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pg.display.set_caption(TITLE)
# create clock for maintaining frame rate
clock = pg.time.Clock()
running: bool = True

# define font
font: pg.font.Font = pg.font.Font("assets/fonts/AtariClassic.ttf", 20)

moving_left: bool = False
moving_right: bool = False
moving_up: bool = False
moving_down: bool = False


# helped function to scale image
def scale_img(image: pg.Surface, scale: int) -> pg.Surface:
    w = image.get_width() * scale
    h = image.get_height() * scale
    return pg.transform.scale(image, (w, h))


# load heart images
heart_empty = pg.image.load("assets/images/items/heart_empty.png").convert_alpha()
heart_empty = scale_img(heart_empty, ITEM_SCALE)

heart_half = pg.image.load("assets/images/items/heart_half.png").convert_alpha()
heart_half = scale_img(heart_half, ITEM_SCALE)

heart_full = pg.image.load("assets/images/items/heart_full.png").convert_alpha()
heart_full = scale_img(heart_full, ITEM_SCALE)

# load weapon images
bow_image = pg.image.load("assets/images/weapons/bow.png").convert_alpha()
bow_image = scale_img(bow_image, WEAPON_SCALE)

# load weapon images
arrow_image = pg.image.load("assets/images/weapons/arrow.png").convert_alpha()
arrow_image = scale_img(arrow_image, WEAPON_SCALE)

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


# function for displaying game info
def draw_info() -> None:
    # draw lives
    half_heart_drawn:bool = False
    for i in range(5):
        if player.health >= ((i + 1) * 20):
            screen.blit(heart_full, (10 + i * 50, 0))
        elif (player.health % 20 > 0) and half_heart_drawn == False:
            screen.blit(heart_half, (10 + i * 50, 0))
            half_heart_drawn = True
        else:
            screen.blit(heart_empty, (10 + i * 50, 0))


dx = 0
dy = 0

# create player
player: Character = Character(100, 100, 10, mob_animations, 0)

# create enemy
enemy: Character = Character(300, 300, 100, mob_animations, 1)

# create player's weapon
bow: Weapon = Weapon(bow_image, arrow_image)

# create sprite groups
arrow_group: pg.sprite.Group = pg.sprite.Group()
damage_text_group: pg.sprite.Group = pg.sprite.Group()

# create empty enemy list
enemy_list: list[Character] = []
enemy_list.append(enemy)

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
    arrow = bow.update(player)
    if arrow != None:
        arrow_group.add(arrow)
    for arr in arrow_group:
        damage, damage_pos = arr.update(enemy_list)
        if damage > 0:
            damage_text = DamageText(damage_pos.centerx, damage_pos.y, damage, RED)
            damage_text_group.add(damage_text)

    # RENDER YOUR GAME HERE
    player.draw(screen)
    bow.draw(screen)
    damage_text_group.update()

    # RENDER ENEMY
    for ene in enemy_list:
        ene.draw(screen)

    # RENDER ARROW
    for arr in arrow_group:
        arr.draw(screen)

    # RENDER DAMAGE TEXT
    damage_text_group.draw(screen)

    # RENDER HEART
    draw_info()

    # flip() the display to put your work on screen
    pg.display.flip()

    clock.tick(FPS)  # limits FPS to 60

pg.quit()
