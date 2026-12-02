import json


class GameStats:
    """Monitoring statistical data in the game "Lerka Invasion II"."""

    def __init__(self, ai_game):
        """Initialize statistical data."""
        self.settings = ai_game.settings
        self.reset_stats()
        self.game_active = False
        self.show_help = False
        self.high_score = self.get_old_high_score()

    def get_old_high_score(self):
        """If exists, retrieve the highscore from the JSON file."""
        try:
            with open('high_score.json') as f:
                return json.load(f)
        except FileNotFoundError:
            return 0

    def reset_stats(self):
        """Set stats to default."""
        self.ships_left = self.settings.ship_limit
        self.lerka_hit = 0
        self.score = 0
        self.level = 1
