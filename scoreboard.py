import pygame.font
from pygame.sprite import Group

from ships_image import ShipsImage


class Scoreboard:
    """Class for scoreboard."""
    def __init__(self, li_game):
        """Initialization of scoreboard properties."""
        self.li_game = li_game
        self.screen = li_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = li_game.settings
        self.stats = li_game.stats

        self.text_color = (0, 0, 0)
        self.font = pygame.font.SysFont(None, 48)

        self.prep_images()

    def prep_images(self):
        """Calls to methods that prepare images."""
        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_ships()

    def prep_score(self):
        """Converting a score into a generated image."""
        rounded_score = round(self.stats.score, -1)
        score_str = "Your score: " + "{:,}".format(rounded_score)
        self.score_image = self.font.render(score_str, True,
                                    self.text_color, self.settings.bg_color)

        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    def prep_high_score(self):
        """Converting highscore into a generated image."""
        high_score = round(self.stats.high_score, -1)
        high_score_str = "Highscore: " + "{:,}".format(high_score)
        self.high_score_image = self.font.render(high_score_str, True,
                                    self.text_color, self.settings.bg_color)

        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = self.score_rect.top

    def prep_level(self):
        """Converting a level number into a generated image."""
        level_str = 'Level: ' + str(self.stats.level)
        self.level_image = self.font.render(level_str, True,
                                    self.text_color, self.settings.bg_color)

        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.screen_rect.right * 0.25
        self.level_rect.top = self.score_rect.top

    def prep_ships(self):
        """Displays the number of ships the player has left."""
        self.ships = Group()
        for ship_number in range(self.stats.ships_left):
            ship = ShipsImage(self.li_game)
            ship.rect.x = 10 + ship_number * ship.rect.width
            ship.rect.y = 10
            self.ships.add(ship)

    def check_high_score(self):
        """Checking whether current score is a new best result at the end of the game."""
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self.prep_high_score()

    def show_score(self):
        """Display score on the screen."""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        if self.stats.game_active:
            self.ships.draw(self.screen)
