import pygame
from pygame.sprite import Sprite


class Ship(Sprite):
    """Клас для керування кораблем."""

    def __init__(self, ai_game):
        """Ініціює корабель і задає його початкову позицію."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        # Завантажує зображення корабля і отримує прямокутник.
        self.image = pygame.image.load('images/ship.bmp')
        self.rect = self.image.get_rect()

        # Кожен новий корабель з'являється в нижньому краї екрану.
        self.rect.midbottom = self.screen_rect.midbottom

        # Збереження осі кординат центра корабля
        self.x = float(self.rect.x)

        # Прапори переміщення: починаємо з нерухомого корабля.
        self.moving_right = False
        self.moving_left = False

    def update(self):
        """Оновлює позицію корабля з урахуванням прапора."""
        # Оновлює атрибут x, не rect.
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed

        # Оновлення фтрибута rect на основі self.x.
        self.rect.x = self.x

    def blitme(self):
        """Малює корабель в заданій позиції."""
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        """Розміщує корабель в центрі нижньої частини екрана."""
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)