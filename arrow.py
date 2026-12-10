import pygame as pg
import math
import random
from typing import Union
from constants import ARROW_SPEED, SCREEN_WIDTH, SCREEN_HEIGHT
from character import Character


class Arrow(pg.sprite.Sprite):
    """Class Arrow"""

    def __init__(self, image: pg.Surface, x: int, y: int, angle: int):
        pg.sprite.Sprite.__init__(self)
        self.orginal_image: pg.Surface = image
        self.x: int = x
        self.y: int = y
        self.angle: int = angle
        self.image = pg.transform.rotate(self.orginal_image, self.angle - 90)
        self.rect: pg.Rect = self.image.get_rect()
        self.rect.center = (x, y)
        # calculate the horizontal and vertical speeeds based on the angle
        self.dx = math.cos(math.radians(self.angle)) * ARROW_SPEED
        self.dy = (
            -math.sin(math.radians(self.angle)) * ARROW_SPEED
        )  # - velocity becuse pygame y coordintae increse down

    def update(
        self, enemy_list: list[Character] = []
    ) -> tuple[int, Union[pg.Rect, None]]:
        damage: int = 0
        damage_pos: Union[pg.Rect, None] = None
        # reposition based on speed
        self.rect.x += self.dx
        self.rect.y += self.dy
        # check if arrow has gone off screen
        if self.rect.left < 0 or self.rect.left > SCREEN_WIDTH:
            self.kill()
        elif self.rect.bottom < 0 or self.rect.top > SCREEN_HEIGHT:
            self.kill()

        if len(enemy_list) > 0:
            for enemy in enemy_list:
                if enemy.rect.colliderect(self.rect) and enemy.alive:                    
                    damage = 10 + random.randint(-5, 5)
                    enemy.health -= damage
                    damage_pos = enemy.rect
                    self.kill()
                    break

        return (damage, damage_pos)

    def draw(self, surface: pg.Surface) -> None:
        surface.blit(
            self.image,
            (
                (self.rect.centerx - int(self.image.get_width() / 2)),
                (self.rect.centery - int(self.image.get_height() / 2)),
            ),
        )
