import pygame.font

class Button:
    """Клас для створення кнопок для гри."""

    def __init__(self, ai_game, msg):
        """Створює атрибути кнопки."""
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        # Призначення розмірів і властивостей кнопок.
        self.width, self.heigth = 200, 50
        self.button_color = (0, 135, 0)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 48)

        # Ствоення об'єкта rect кнопки і вирівнювання по центру екрана.
        self.rect = pygame.Rect(0, 0, self.width, self.heigth)
        self.rect.center = self.screen_rect.center

        # Повідомлення кнопки створюється тільки один раз.
        self._prep_msg(msg)

    def _prep_msg(self, msg):
        """Перетворює msg в прямокутник і вирівнює текст по центру."""
        self.msg_image = self.font.render(msg, True, self.text_color,
                self.button_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        """Відтворює пусту кнопку і виводить повідомлення."""
        self.screen.fill(self.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)