import pygame
from pygame.sprite import Group, Sprite


class Bullet(Sprite, Group):
    """Class used to manage front bullets."""

    def __init__(self, li_game):
        """Creates Bullet object in current position."""
        super().__init__()
        self.screen = li_game.screen
        self.settings = li_game.settings
        self.color = li_game.settings.bullet_color

        # Utworzenie prostokąta pocisku w punkcie (0, 0), a następnie
        # zdefiniowanie dla niego odpowiedniego położenia.
        self.rect = pygame.Rect(0, 0, self.settings.bullet_width,
                                self.settings.bullet_height)
        self.rect.midright = li_game.ship.rect.midright

        # Położenie pocisku jest zdefiniowane za
        # pomocą wartości zmiennoprzecinkowej.
        self.x = float(self.rect.x)

    def update(self):
        """Moving bullet on the screen."""
        # Update position of a bullet.
        self.x += self.settings.bullet_speed
        # Update position of a bullets rect.
        self.rect.x = int(self.x)

    def draw_bullet(self):
        """Display button on the screen."""
        pygame.draw.rect(self.screen, self.color, self.rect)
