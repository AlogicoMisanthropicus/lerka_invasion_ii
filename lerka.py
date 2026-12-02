import pygame
from pygame.sprite import Sprite

from ships_image import ShipsImage


class Lerka(Sprite):
    """A class representing a single Lerka in the fleet."""

    def __init__(self, li_game):
        """Initialize Lerka and determination of its position."""
        super().__init__()
        self.screen = li_game.screen
        self.settings = li_game.settings
        self.screen_rect = li_game.screen.get_rect()

        self.image = pygame.image.load('images/lerka.bmp')
        self.rect = self.image.get_rect()

        self.ship_image = ShipsImage(self)

        self.rect.topright = self.screen_rect.topright
        self.y = self.rect.y
        self.x = self.rect.x

    def check_edges(self):
        """Returns True if Lerka touches edge of the screen."""
        screen_rect = self.screen.get_rect()
        if self.rect.bottom >= screen_rect.height or (self.rect.top <=
                                            self.ship_image.rect.bottom + 10):
            return True

    def update(self):
        """Lerka moves toward the ship in a zigzag pattern."""
        self.y += self.settings.lerka_speed_y * self.settings.fleet_direction
        self.rect.y = self.y
        self.x -= self.settings.lerka_speed_x
        self.rect.x = self.x
