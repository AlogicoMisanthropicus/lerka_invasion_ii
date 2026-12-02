import pygame
from pygame.sprite import AbstractGroup, Sprite


class RocketA(Sprite, AbstractGroup):
    """A class for managing side-rocket A."""

    def __init__(self, li_game):
        """Creation of rocket A at the current position."""
        super().__init__()
        self.screen = li_game.screen
        self.settings = li_game.settings
        self.color = li_game.settings.rocket_ab_color

        self.rect = pygame.Rect(0, 0, self.settings.rocket_ab_width,
                                self.settings.rocket_ab_height)
        self.rect.midbottom = li_game.ship.rect.midtop

        self.y = float(self.rect.y)

    def update(self):
        """Moving rocket A across the screen."""
        self.y -= self.settings.rockets_speed
        self.rect.y = self.y

    def draw_rocket_a(self):
        pygame.draw.rect(self.screen, self.color, self.rect)
