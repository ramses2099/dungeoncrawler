import pygame as pg
import math


class Weapon:
    """Class Weapon"""
    def __init__(self, image:pg.surface.Surface):
        self.original_image = image
        self.angle = 0
        self.image = pg.transform.rotate(self.original_image, self.angle)
        self.rect = self.image.get_rect()

    def update(self, player):
        self.rect.center = player.rect.center

        pos = pg.mouse.get_pos()
        x_dist = pos[0] - self.rect.centerx
        y_dist = -(
            pos[1] - self.rect.centery
        )  # -ve because pygame y coordinate increase dow the screen

        self.angle = math.degrees(math.atan2(x_dist, y_dist))

    def draw(self, surface):
        self.image = pg.transform.rotate(self.original_image, self.angle)
        surface.blit(
            self.image,
            (
                (self.rect.centerx - int(self.image.get_width() / 2)),
                (self.rect.centery - int(self.image.get_height() / 2)),
            ),
        )
