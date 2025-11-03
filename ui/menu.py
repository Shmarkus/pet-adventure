"""
Menu - Building menu system
============================
Shows options when inside a building.
"""

from config.settings import *
from pygame import Rect, K_x, K_1, K_2, K_3, K_4, K_5, K_6, K_7, K_8, K_9


class Menu:
    """
    A menu with options.

    Displays when player enters a building.
    """

    def __init__(self, title):
        """
        Create a menu.

        Args:
            title: Menu title
        """
        self.title = title
        self.options = []
        self.visible = False

    def add_option(self, text, action):
        """
        Add a menu option.

        Args:
            text: Option text (e.g., "Buy food")
            action: Function to call when selected
        """
        self.options.append({
            'text': text,
            'action': action
        })

    def show(self):
        """Show the menu"""
        self.visible = True

    def hide(self):
        """Hide the menu"""
        self.visible = False

    def handle_key(self, key):
        """
        Handle key press.

        Args:
            key: The key pressed (pygame key constant)

        Returns:
            True if menu should stay open, False to close
        """
        # X to close
        if key == K_x:
            return False

        # Number keys to select option
        number_keys = [K_1, K_2, K_3, K_4, K_5, K_6, K_7, K_8, K_9]
        for i, key_const in enumerate(number_keys):
            if key == key_const and i < len(self.options):
                # Execute action
                self.options[i]['action']()
                break

        return True

    def draw(self, screen):
        """
        Draw the menu.

        Args:
            screen: Pygame Zero screen
        """
        if not self.visible:
            return

        # Semi-transparent background
        screen.draw.filled_rect(
            Rect(200, 150, 400, 300),
            (0, 0, 0, 220)
        )

        # Border
        screen.draw.rect(
            Rect(200, 150, 400, 300),
            COLOR_WHITE
        )

        # Title
        screen.draw.text(
            self.title,
            (250, 170),
            color=COLOR_YELLOW,
            fontsize=28
        )

        # Options
        for i, option in enumerate(self.options):
            y = 220 + i * 40
            text = f"[{i+1}] {option['text']}"
            screen.draw.text(
                text,
                (250, y),
                color=COLOR_WHITE,
                fontsize=20
            )

        # Instructions
        screen.draw.text(
            "Press number to select, X to close",
            (250, 400),
            color=COLOR_WHITE,
            fontsize=16
        )
