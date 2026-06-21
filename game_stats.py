class GameStats:
    """Відстежує статистику для гри "Вторгнення інопланетян"."""

    def __init__(self,ai_game):
        """Ініціює статистику."""
        self.settings = ai_game.settings
        self.reset_stats()
        # Рекорд не обнуляється.
        self.high_score = 0

    def reset_stats(self):
        """Ініціація статистики, змінюється в процесі гри."""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1