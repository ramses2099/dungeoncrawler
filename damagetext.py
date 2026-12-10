import pygame as pg


class DamageText(pg.sprite.Sprite):
    """Class Damage Text"""

    def __init__(
        self, x: int, y: int, damage: int, color: tuple[int, int, int] = (255, 255, 255)
    ) -> None:
        pg.sprite.Sprite.__init__(self)
        self.font: pg.font.Font = pg.font.Font("assets/fonts/AtariClassic.ttf", 20)
        self.image = self.font.render(str(damage), True, color)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.counter = 0

    def update(self) -> None:
        # move damage text up
        self.rect.y -= 1
        # delete the counter after a few seconds
        self.counter += 1
        if self.counter > 30:
            self.kill()

