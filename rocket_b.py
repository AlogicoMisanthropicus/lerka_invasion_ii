import pygame
from pygame.sprite import AbstractGroup, Sprite


class RocketB(Sprite, AbstractGroup):
    """A class for managing side-rocket B."""

    def __init__(self, li_game):
        """Creation of rocket B at the current position."""
        super().__init__()
        self.screen = li_game.screen
        self.settings = li_game.settings
        self.color = li_game.settings.rocket_ab_color

        self.rect = pygame.Rect(0, 0, self.settings.rocket_ab_width,
                                self.settings.rocket_ab_height)
        self.rect.midtop = li_game.ship.rect.midbottom

        self.y = float(self.rect.y)

    def update(self):
        """Moving rocket B across the screen."""
        self.y += self.settings.rockets_speed
        self.rect.y = self.y

    def draw_rocket_b(self):
        pygame.draw.rect(self.screen, self.color, self.rect)
