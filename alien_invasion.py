import sys
from time import sleep

import pygame

from settings import Settings
from game_stats import GameStats
from ship import Ship
from bullet import Bullet
from alien import Alien
from button import Button
from scoreboard import Scoreboard

class AlienInvasion:
    """Клас для керування ресурсами і поведінкою гри."""

    def __init__(self):
        """Ініціює гру і створює ігровий ресурс."""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        # self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        # self.settings.screen_width = self.screen.get_rect().width
        # self.settings.screen_height = self.screen.get_rect().height

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))

        pygame.display.set_caption("Alien Invasion")

        # Створення екземпляра для збереження ігрової статистики.
        self.stats = GameStats(self)
        self.sb = Scoreboard(self)

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self._create_fleet()
        # Гра "Вторгнення прибульців" запущена в неактивному стані.
        self.game_active = False

        # Створення кнопки Play.
        self.play_button = Button(self, "Play")

    def run_game(self):
        """Запускає основний цикл гри."""
        while True:
            self._check_events()

            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()

            self._update_screen()
            # fps кадри в секунду.
            self.clock.tick(60)
    
    def _check_events(self):
            """Обробляє натискання клавіш і подій мишки."""
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    self._check_keydown_events(event)
                elif event.type == pygame.KEYUP:
                    self._check_keyup_events(event)
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = pygame.mouse.get_pos()
                    self._check_play_button(mouse_pos)
    
    def _check_keydown_events(self, event):
        """Реагує на натискання клавіш."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        # Закриття гри.
        elif event.key == pygame.K_q:
             sys.exit()
        elif event.key == pygame.K_SPACE:
             self._fire_bullet()

    def _check_keyup_events(self, event):
        """Реагує на відпускання клавіш."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _check_fleet_edges(self):
        """Реагує на досягнення прибульцем краю екрана."""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break
            
    def _change_fleet_direction(self):
        """Опускає весь флот і змінює його напрямок."""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _check_play_button(self, mouse_pos):
        """Запускає нову гру при натисканні кнопки Play."""
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.game_active:
            # Скидання ігрової статистики
            self.settings.initialize_dynamic_settings()
            self.stats.reset_stats()
            self.sb.prep_score()
            self.sb.prep_level()
            self.sb.prep_ships()
            self.game_active = True

            # Створення груп aliens і bullets.
            self.bullets.empty()
            self.aliens.empty()

            # Створення нового флоту і розміщення в центрі.
            self._create_fleet()
            self.ship.center_ship()

            # Показник миші ховається.
            pygame.mouse.set_visible(False)

    def _fire_bullet(self):
        """Створює новий снаряд і додає його в групу bullets."""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)        

    def _update_screen(self):
            """Обновляє зображення на екрані і відтворює новий екран."""
            self.screen.fill(self.settings.bg_color)
            for bullet in self.bullets.sprites():
                bullet.draw_bullet()
            self.ship.blitme()
            self.aliens.draw(self.screen)

            # Виведення інформації про рахунок.
            self.sb.show_score()

            # Кнопка Play відтворюється в тому випадку, якщо гра неактивна.
            if not self.game_active:
                self.play_button.draw_button()

            pygame.display.flip()

    def _update_bullets(self):
        """Оновлює позицію снаряда і знищує старі снаряди."""
        # Оновлення позиції снаряда.
        self.bullets.update()

        # Видалення снарядів, що вийшли за край екрану.
        for bullet in self.bullets.copy():
                if bullet.rect.bottom <= 0:
                    self.bullets.remove(bullet)

        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        # Перевірка попадань в прибульців.
        # При знайденні попадання видаоляє снаряд і прибульця.
        collisions = pygame.sprite.groupcollide(
                   self.bullets, self.aliens, True, True)
        if collisions:
            for aliens in collisions.values():
                self.stats.score += self.settings.alien_points * len(aliens)
            self.sb.prep_score()
            self.sb.check_high_score()
        if not self.aliens:
            # Видалення існуючих снарядів і створення нового флоту.
            self.bullets.empty()
            self._create_fleet()
            self.settings.increase_speed()

            # Збільшення рівня.
            self.stats.level += 1
            self.sb.prep_level()

    def _update_aliens(self):
        """
        Перевіряє чи досяг флот краю екрана, з наступним оновленям
        позицій всіх прибульців у флоті.
        """
        self._check_fleet_edges()
        self.aliens.update()

        # Перервірка колізії "прибулець - корабель".
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()

        # Перевіряє чи зіткнулися прибульці з нижнім краєм екрану
        self._check_alliens_bottom()

    def _create_fleet(self):
        """Створення флоту прибульців."""
        # Створення прибульця і додавання інших, поки є місце.
        # Відстань між прибульцями складає одну ширину і одну висоту прибулця.
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size

        current_x, current_y = alien_width, alien_height
        while current_y < (self.settings.screen_height - 3 * alien_height):
            while current_x < (self.settings.screen_width - 2 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width

            # Кінець ряду: скидання значення x і інкременує значення y.
            current_x = alien_width
            current_y += 2 * alien_height
    
    def _create_alien(self, x_position, y_position):
        """Створення прибульця і розміщення його в флот."""
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _ship_hit(self):
        """Обробляє зіткнення корабля з прибульцем."""
        # Зменшує ships_left.
        if self.stats.ships_left > 0:
            # Зменшення ships_left і оновлення панелі рахунку.
            self.stats.ships_left -= 1
            self.sb.prep_ships()
            # Очистка груп aliens і bullets
            self.aliens.empty()
            self.bullets.empty()

            # Створення нового флоту і розміщення в центрі корабля.
            self._create_fleet()
            self.ship.center_ship()

            # Пауза.
            sleep(0.5)
        else:
            self.game_active = False
            pygame.mouse.set_visible(True)

    def _check_alliens_bottom(self):
        """Перевіряє чи прибульці дійшли до низу екрана."""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                # Відбувається те саме коли зіткнення з кораблем.
                self._ship_hit()
                break


if __name__ == '__main__':
    # Створення екземпляра і запуск гри.
    ai = AlienInvasion()
    ai.run_game()