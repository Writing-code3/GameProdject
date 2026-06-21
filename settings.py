class Settings:
    """Клас для зберігання всіх налаштувань гри "Вторгнення прибульців"."""

    def __init__(self):
        """Ініціює налаштування гри."""
        # Параметр екрана
        self.screen_width = 1200
        self.screen_height = 800
        # Колір фона
        self.bg_color = (230, 230, 230)
        
        # Налаштування корабля.
        self.ship_limit = 3

        # Параметр снаряда
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        # Максимальна кількість снарядів
        self.bullets_allowed = 3

        # Налаштування прибульця
        self.fleet_drop_speed = 10

        # Темп прискорення гри.
        self.speedup_scale = 1.1
        # Темп росту ціни прибульця.
        self.score_scale = 1.5

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Створення налаштувань, які змінюються під час гри."""
        self.ship_speed = 1.5
        self.bullet_speed = 2.5
        self.alien_speed = 1.0
        
        # fleet_direction = 1 позначає рух вправо, а -1 - вліво.
        self.fleet_direction = 1

        # Підрахунок балів.
        self.alien_points = 50

    def increase_speed(self):
        """Збільшення налаштування швидкості і ціни прибульця."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale

        self.alien_points = int(self.alien_points * self.score_scale)