"""
Game - Main game controller
============================
Manages the game state and coordinates all systems.
"""

from config.settings import *
from engine.world import World
from engine.player import Player


class Game:
    """
    Main game controller.

    Coordinates world, player, and all game systems.
    """

    def __init__(self):
        # Create world
        self.world = World()

        # Create player
        self.player = Player(PLAYER_START_X, PLAYER_START_Y)

        # Game state
        self.paused = False

        # Phase 3 attributes (not used yet)
        self.money = STARTING_MONEY
        self.hunger = STARTING_HUNGER
        self.happiness = STARTING_HAPPINESS

    def update(self, keyboard):
        """
        Update game state.

        Called every frame.

        Args:
            keyboard: Pygame Zero keyboard object
        """
        if self.paused:
            return

        # Handle player movement
        if keyboard.up or keyboard.w:
            self.player.try_move(0, -1, self.world)
        elif keyboard.down or keyboard.s:
            self.player.try_move(0, 1, self.world)
        elif keyboard.left or keyboard.a:
            self.player.try_move(-1, 0, self.world)
        elif keyboard.right or keyboard.d:
            self.player.try_move(1, 0, self.world)

    def draw(self, screen):
        """
        Draw everything.

        Args:
            screen: Pygame Zero screen object
        """
        # Clear screen
        screen.clear()
        screen.fill(COLOR_SKY)

        # Draw world
        self.world.draw(screen)

        # Draw player
        self.player.draw(screen)

        # Draw instructions (Phase 1 only)
        screen.draw.text(
            "Arrow keys or WASD to move",
            (10, SCREEN_HEIGHT - 30),
            color=COLOR_WHITE,
            fontsize=20
        )
