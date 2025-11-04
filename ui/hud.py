"""
HUD - Heads-Up Display
=======================
Shows stats, money, inventory at top of screen.
"""

from config.settings import *
from pygame import Rect


class HUD:
    """
    Heads-up display for game stats.

    Shows hunger, happiness, money, inventory.
    """

    def __init__(self):
        self.bar_width = 150
        self.bar_height = 20
        self.margin = 10

    def draw_stat_bar(self, screen, x, y, label, stat, color):
        """
        Draw a stat bar.

        Args:
            screen: Pygame Zero screen
            x, y: Position
            label: Text label (e.g., "Hunger")
            stat: Stat object
            color: Bar color
        """
        # Draw label
        screen.draw.text(
            label,
            (x, y),
            color=COLOR_WHITE,
            fontsize=18
        )

        # Draw bar background
        bar_y = y + 20
        screen.draw.rect(
            Rect(x, bar_y, self.bar_width, self.bar_height),
            COLOR_WHITE
        )

        # Draw filled portion
        fill_width = int(self.bar_width * stat.get_percentage())
        if fill_width > 0:
            screen.draw.filled_rect(
                Rect(x + 2, bar_y + 2, fill_width - 4, self.bar_height - 4),
                color
            )

        # Draw value text
        screen.draw.text(
            f"{int(stat.value)}/{stat.max}",
            (x + self.bar_width + 10, bar_y),
            color=COLOR_WHITE,
            fontsize=16
        )

    def draw(self, screen, game):
        """
        Draw the HUD.

        Args:
            screen: Pygame Zero screen
            game: The game object
        """
        # Semi-transparent background
        screen.draw.filled_rect(
            Rect(0, 0, SCREEN_WIDTH, 80),
            (0, 0, 0, 180)
        )

        # Hunger bar
        self.draw_stat_bar(
            screen,
            self.margin,
            self.margin,
            "Hunger",
            game.hunger,
            COLOR_RED
        )

        # Happiness bar
        self.draw_stat_bar(
            screen,
            self.margin,
            self.margin + 50,
            "Happiness",
            game.happiness,
            COLOR_YELLOW
        )

        # Money
        screen.draw.text(
            f"Money: ${game.money}",
            (SCREEN_WIDTH - 150, self.margin),
            color=COLOR_GREEN,
            fontsize=24
        )

        # Inventory
        screen.draw.text(
            f"Food: {game.food_count}  Toys: {game.toy_count}",
            (SCREEN_WIDTH - 200, self.margin + 40),
            color=COLOR_WHITE,
            fontsize=18
        )

        # Quest items
        screen.draw.text(
            f"Book: {game.book_count}  Coffee: {game.coffee_count}",
            (SCREEN_WIDTH - 200, self.margin + 60),
            color=COLOR_YELLOW,
            fontsize=16
        )
