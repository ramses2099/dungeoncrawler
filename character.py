import pygame as pg
import math
from constants import RED, OFFSET, SCALE


class Character:
    """Class Character"""

    def __init__(
        self, x: int, y: int, health: int, mob_animations: list, char_type: int
    ) -> None:
        self.char_type: int = char_type
        self.score: int = 0
        self.flip: bool = False
        self.animation_list: list = mob_animations[self.char_type]
        self.frame_index: int = 0
        self.action: int = 0  # 0:idle 1:run
        self.running: bool = False
        self.update_time: int = pg.time.get_ticks()
        self.health: int = health
        self.alive: bool = True
        self.image: pg.Surface = self.animation_list[self.action][self.frame_index]
        self.rect = pg.Rect(0, 0, 40, 40)
        self.rect.center = (x, y)

    def move(self, dx: int, dy: int) -> None:
        self.running = False

        if dx != 0 or dy != 0:
            self.running = True

        if dx < 0:
            self.flip = True
        if dx > 0:
            self.flip = False

        # control diagonal speed
        if dx != 0 and dy != 0:
            dx = dx * (math.sqrt(2) / 2)
            dy = dy * (math.sqrt(2) / 2)

        self.rect.x += dx
        self.rect.y += dy

    def update(self) -> None:
        # check if character has died
        if self.health <= 0:
            self.health = 0
            self.alive = False

        # check what action the playe is preforming
        if self.running == True:
            self.update_action(1)  # 1:run
        else:
            self.update_action(0)  # 0:idle

        animation_cooldown = 70
        self.image = self.animation_list[self.action][self.frame_index]
        if pg.time.get_ticks() - self.update_time > animation_cooldown:
            self.frame_index += 1
            self.update_time = pg.time.get_ticks()
        # chech if the animation has finished
        if self.frame_index >= len(self.animation_list[self.action]):
            self.frame_index = 0

    def update_action(self, new_action: int) -> None:
        # check if hte new action is diff to the previous one
        if new_action != self.action:
            self.action = new_action
            # update the animation settings
            self.frame_index = 0
            self.update_time = pg.time.get_ticks()

    def draw(self, surface: pg.Surface) -> None:
        flipped_image: pg.Surface = pg.transform.flip(self.image, self.flip, False)
        if self.char_type == 0:
            surface.blit(flipped_image, (self.rect.x, self.rect.y - (SCALE * OFFSET)))
        else:
            surface.blit(flipped_image, self.rect)
        pg.draw.rect(surface, RED, self.rect, 1)
