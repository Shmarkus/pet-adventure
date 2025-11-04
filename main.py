"""
Dog Care Adventure - Main Entry Point
======================================
⭐ RUN THIS FILE TO START THE GAME! ⭐

Run with: python main.py
Or press Shift+F10 in IntelliJ/PyCharm
"""

import pgzrun
from config.settings import *
from engine.game import Game

# Set window properties
WIDTH = SCREEN_WIDTH
HEIGHT = SCREEN_HEIGHT
TITLE = "Dog Care Adventure"

# Create game instance
game = Game()


def update():
    """
    Update game state.

    Called 60 times per second by Pygame Zero.
    """
    game.update(keyboard)


def draw():
    """
    Draw everything.

    Called 60 times per second by Pygame Zero.
    """
    game.draw(screen)


def on_key_down(key):
    """
    Handle key press events.

    Args:
        key: The key that was pressed
    """
    global game

    # SPACE to start the game
    if not game.game_started and key == keys.SPACE:
        game.game_started = True
        return

    # R to restart after game over or win (handle here to properly recreate game object)
    if (game.game_over or game.game_won) and key == keys.R:
        game = Game()
        return

    # Pass to game
    game.on_key_down(key)

    # P to pause/unpause
    if key == keys.P:
        game.paused = not game.paused


# Start the game!
pgzrun.go()
