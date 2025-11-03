"""
Game - Main game controller
============================
Manages the game state and coordinates all systems.
"""

from config.settings import *
from engine.world import World
from engine.player import Player
from locations import Home, FoodStore, ToyStore, Park, ChoreHouse
from pygame import K_e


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

        # Create and add buildings
        self._setup_buildings()

        # Track which building we're in
        self.current_building = None

        # Game state
        self.paused = False

        # Phase 3 attributes (not used yet)
        self.money = STARTING_MONEY
        self.hunger = STARTING_HUNGER
        self.happiness = STARTING_HAPPINESS

    def _setup_buildings(self):
        """Create all buildings and add them to the world"""
        # ⭐ ADD NEW BUILDINGS HERE!
        buildings = [
            Home(),
            FoodStore(),
            ToyStore(),
            Park(),
            ChoreHouse(),
        ]

        for building in buildings:
            self.world.add_building(building)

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

    def on_key_down(self, key):
        """
        Handle key press.

        Called from main.py when a key is pressed.
        """
        # E to enter building
        if key == K_e:
            building = self.world.get_building_at_player(self.player)
            if building:
                building.enter(self)

    def draw(self, screen):
        """
        Draw everything.

        Args:
            screen: Pygame Zero screen object
        """
        # Clear screen
        screen.clear()
        screen.fill(COLOR_SKY)

        # Draw world (includes buildings now)
        self.world.draw(screen)

        # Draw player
        self.player.draw(screen)

        # Draw hint if at building entrance
        building = self.world.get_building_at_player(self.player)
        if building:
            hint = f"Press E to enter {building.name}"
            screen.draw.text(
                hint,
                (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 30),
                color=COLOR_YELLOW,
                fontsize=20
            )
        else:
            # Draw instructions when not at building
            screen.draw.text(
                "Arrow keys or WASD to move",
                (10, SCREEN_HEIGHT - 30),
                color=COLOR_WHITE,
                fontsize=20
            )
