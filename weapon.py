import pygame as pg
import math
from arrow import Arrow
from typing import Union


class Weapon:
    """Class Weapon"""

    def __init__(self, image: pg.surface.Surface, arrow_image: pg.surface.Surface):
        self.original_image = image
        self.angle = 0
        self.image = pg.transform.rotate(self.original_image, self.angle)
        self.rect = self.image.get_rect()
        self.arrow_image = arrow_image
        self.fired: bool = False
        self.last_shot = pg.time.get_ticks()
        self.shot_cooldown: int = 300

    def update(self, player) -> Union[Arrow, None]:
        arrow: Union[Arrow, None] = None
        self.rect.center = player.rect.center

        pos = pg.mouse.get_pos()
        x_dist = pos[0] - self.rect.centerx
        y_dist = (
            pos[1] - self.rect.centery
        )  # -ve because pygame y coordinate increase dow the screen

        self.angle = math.degrees(math.atan2(x_dist, y_dist))

        if (
            pg.mouse.get_pressed()[0]
            and self.fired == False
            and (pg.time.get_ticks() - self.last_shot) >= self.shot_cooldown
        ):
            arrow = Arrow(
                self.arrow_image, self.rect.centerx, self.rect.centery, self.angle
            )
            self.fired = True
            self.last_shot = pg.time.get_ticks()
        if pg.mouse.get_pressed()[0] == False:
            self.fired = False

        return arrow

    def draw(self, surface):
        self.image = pg.transform.rotate(self.original_image, self.angle)
        surface.blit(
            self.image,
            (
                (self.rect.centerx - int(self.image.get_width() / 2)),
                (self.rect.centery - int(self.image.get_height() / 2)),
            ),
        )
