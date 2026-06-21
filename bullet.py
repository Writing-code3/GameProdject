import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
    """Клас для керування снарядами, випущеними кораблем."""

    def __init__(self, ai_game):
        """Створює об'єкт снаряду в теперішній позиції корабля."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullet_color

        # Створення снаряду в позиції (0, 0) і призначення правильної позиції.
        self.rect = pygame.Rect(0, 0, self.settings.bullet_width,
                                self.settings.bullet_height)
        self.rect.midtop = ai_game.ship.rect.midtop

        # Позиція снаряда зберігається в істотному форматі.
        self.y = float(self.rect.y)

    def update(self):
        """Переміщує снаряд вверх по екрану."""
        # Оновлення точної позиції снаряду.
        self.y -= self.settings.bullet_speed
        # Оновлення позиції прямокутника.
        self.rect.y = self.y

    def draw_bullet(self):
        """Виводить снаряд на екран."""
        pygame.draw.rect(self.screen, self.color, self.rect)