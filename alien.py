import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """Клас, представляє одного прибулця."""

    def __init__(self, ai_game):
        """Ініціює прибулця і задає його початкову позицію."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        # Завантаження зображення прибулця і призначення атрибута rect.
        self.image = pygame.image.load('images/alien.bmp')
        self.rect = self.image.get_rect()

        # Завантаження зображення прибулця в лівім верхнім краю екрану.
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # збереження точної горизонтальної позиції прибулця.
        self.x = float(self.rect.x)

    def check_edges(self):
        """Повертає True, якщо прибулець знаходиться в лівім краї екрана."""
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)

    def update(self):
        """Переміщення прибульця вправо."""
        self.x += self.settings.alien_speed  * self.settings.fleet_direction
        self.rect.x = self.x