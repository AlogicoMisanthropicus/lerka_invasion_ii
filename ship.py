import pygame
from ships_image import ShipsImage


class Ship(pygame.sprite.Sprite):
    """A class designed for managing a spaceship."""

    def __init__(self, li_game):
        """Initialization of the spaceship and its initial position."""
        super().__init__()

        self.screen = li_game.screen
        self.settings = li_game.settings
        self.screen_rect = li_game.screen.get_rect()

        # Wczytanie obrazu statku kosmicznego i pobranie jego prostokąta.
        self.image = pygame.image.load('images/ship.bmp')
        self.rect = self.image.get_rect()

        # Każdy nowy statek kosmiczny pojawia się na środku ekranu.
        self.rect.midleft = self.screen_rect.midleft

        # Położenie pionowe statku jest przechowywane w postaci
        # liczby zmiennoprzecinkowej.
        self.y = float(self.rect.y)

        self.ship_image = ShipsImage(self)

        # Opcje wskazujące na poruszanie się statku.
        self.moving_up = False
        self.moving_down = False
        self.moving_left = False
        self.moving_right = False

    def update(self):
        """Update of the spaceship position."""
        # Updating the y-coordinate value of the ship
        if self.moving_up and self.rect.top > self.ship_image.rect.height + 10:
            self.y -= self.settings.ship_speed
        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.y += self.settings.ship_speed
        if self.moving_left and self.rect.left > self.screen_rect.left:
            self.x -= self.settings.ship_speed
        if self.moving_right and self.rect.right < self.screen_rect.width:
            self.x += self.settings.ship_speed

        # Updating the y-coordinate value of the ship's rect
        self.rect.y = self.y
        self.rect.x = self.x

    def blitme(self):
        """Displays the spaceship at its current position."""
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        """Positioning the ship in the middle,
        near the left-center edge of the screen."""
        self.rect.midleft = self.screen_rect.midleft
        self.y = float(self.rect.y)
        self.x = float(self.rect.x)
