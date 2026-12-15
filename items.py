import pygame as pg
from character import Character
from constants import MAX_HEALTH


class Item(pg.sprite.Sprite):
    """Class Item"""

    def __init__(self, x: int, y: int, item_type: int, animation_list: list) -> None:
        pg.sprite.Sprite.__init__(self)
        self.item_type: int = item_type  # 0: coin 1: health potion
        self.animation_list: list = animation_list
        self.frame_index: int = 0
        self.update_time: int = pg.time.get_ticks()
        self.animation_cooldown: int = 150  # handle animation
        self.image: pg.Surface = self.animation_list[self.frame_index]
        self.rect: pg.Rect = self.image.get_rect()
        self.rect.center = (x, y)

    def update(self, player: Character) -> None:
        # check to see if item has been collected by the player
        if self.rect.colliderect(player.rect):
            if self.item_type == 0:
                player.score += 1
            elif self.item_type == 1:
                player.health += 10
                if player.health > MAX_HEALTH:
                    player.health = MAX_HEALTH
            self.kill()

        # updte image
        self.image = self.animation_list[self.frame_index]
        # check if enough time has passed since the last update
        if pg.time.get_ticks() - self.update_time > self.animation_cooldown:
            self.frame_index += 1
            self.update_time = pg.time.get_ticks()
        # check if the animation has finished
        if self.frame_index >= len(self.animation_list):
            self.frame_index = 0

    def draw(self, screen: pg.Surface):
        screen.blit(self.image, self.rect)
