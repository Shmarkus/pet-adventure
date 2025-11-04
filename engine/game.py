"""
Game - Main game controller
============================
Manages the game state and coordinates all systems.
"""

from config.settings import *
from engine.world import World
from engine.player import Player
from locations import Home, FoodStore, ToyStore, Park, ChoreHouse, Library, School, Cafe, EmptyBuilding
from entities.stat import DecayingStat
from ui.hud import HUD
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

        # Game mechanics (Phase 3!)
        self.money = STARTING_MONEY
        self.hunger = DecayingStat(STARTING_HUNGER, 0, 100, HUNGER_DECAY)
        self.happiness = DecayingStat(STARTING_HAPPINESS, 0, 100, HAPPINESS_DECAY)
        self.food_count = STARTING_FOOD
        self.toy_count = STARTING_TOYS

        # Toy quality system - list storing happiness value of each toy
        self.toys = [2] * STARTING_TOYS  # Start with basic toys (2 happiness each)

        # Quest items
        self.book_count = 0
        self.coffee_count = 0

        # UI
        self.hud = HUD()
        self.current_menu = None

        # Game state
        self.game_started = False
        self.paused = False
        self.game_over = False
        self.game_over_reason = ""
        self.game_won = False
        self.message = ""
        self.message_timer = 0

    def _setup_buildings(self):
        """Create all buildings and add them to the world"""
        # ⭐ ADD NEW BUILDINGS HERE!
        buildings = [
            # North side of town square
            Home(),
            FoodStore(),
            Library(),
            ToyStore(),
            School(),
            # South side of town square
            ChoreHouse(),
            Cafe(),
            Park(),
            EmptyBuilding(),
        ]

        for building in buildings:
            self.world.add_building(building)

        # Generate decorative elements on grass tiles
        self.world.generate_bushes(count=25)
        self.world.generate_trees(count=15)

    def update(self, keyboard):
        """
        Update game state.

        Called every frame.

        Args:
            keyboard: Pygame Zero keyboard object
        """
        if not self.game_started or self.paused or self.game_over or self.game_won:
            return

        # Update stats
        self.hunger.update(1/60)  # Assuming 60 FPS
        self.happiness.update(1/60)

        # Check win condition
        if self.happiness.is_full():
            self.game_won = True
            return

        # Check game over
        if self.hunger.is_empty():
            self.game_over = True
            self.game_over_reason = "Your dog got too hungry!"

        if self.happiness.is_empty():
            self.game_over = True
            self.game_over_reason = "Your dog got too sad!"

        # Handle player movement
        if keyboard.up or keyboard.w:
            self.player.try_move(0, -1, self.world)
        elif keyboard.down or keyboard.s:
            self.player.try_move(0, 1, self.world)
        elif keyboard.left or keyboard.a:
            self.player.try_move(-1, 0, self.world)
        elif keyboard.right or keyboard.d:
            self.player.try_move(1, 0, self.world)

        # Update message timer
        if self.message_timer > 0:
            self.message_timer -= 1/60
            if self.message_timer <= 0:
                self.message = ""

    def show_message(self, text, duration=2.0):
        """
        Show a message to the player.

        Args:
            text: Message text
            duration: How long to show (seconds)
        """
        self.message = text
        self.message_timer = duration

    def on_key_down(self, key):
        """
        Handle key press.

        Called from main.py when a key is pressed.
        Note: R key for restart is handled in main.py
        """
        # If menu is open, pass key to menu
        if self.current_menu and self.current_menu.visible:
            should_stay_open = self.current_menu.handle_key(key)
            if not should_stay_open:
                self.current_menu.hide()
                self.current_menu = None
            return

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

        # Draw HUD
        self.hud.draw(screen, self)

        # Draw message
        if self.message:
            screen.draw.text(
                self.message,
                (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 60),
                color=COLOR_YELLOW,
                fontsize=24
            )

        # Draw building hint
        building = self.world.get_building_at_player(self.player)
        if building and not self.current_menu:
            hint = f"Press E to enter {building.name}"
            screen.draw.text(
                hint,
                (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 30),
                color=COLOR_YELLOW,
                fontsize=20
            )

        # Draw menu (if open)
        if self.current_menu:
            self.current_menu.draw(screen)

        # Draw start screen
        if not self.game_started:
            self.draw_start_screen(screen)

        # Draw win screen
        if self.game_won:
            self.draw_win_screen(screen)

        # Draw game over
        if self.game_over:
            self.draw_game_over(screen)

    def draw_game_over(self, screen):
        """Draw game over screen"""
        from pygame import Rect

        # Dark overlay
        screen.draw.filled_rect(
            Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT),
            (0, 0, 0, 200)
        )

        # Game over text
        screen.draw.text(
            "GAME OVER",
            (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 50),
            color=COLOR_RED,
            fontsize=48
        )

        screen.draw.text(
            self.game_over_reason,
            (SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 20),
            color=COLOR_WHITE,
            fontsize=24
        )

        screen.draw.text(
            "Press R to restart",
            (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 + 80),
            color=COLOR_YELLOW,
            fontsize=20
        )

    def draw_win_screen(self, screen):
        """Draw win screen"""
        from pygame import Rect

        # Dark overlay
        screen.draw.filled_rect(
            Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT),
            (0, 0, 0, 200)
        )

        # Win text
        screen.draw.text(
            "YOU WIN!",
            (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 50),
            color=COLOR_GREEN,
            fontsize=48
        )

        screen.draw.text(
            "Your dog is perfectly happy!",
            (SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 20),
            color=COLOR_WHITE,
            fontsize=24
        )

        screen.draw.text(
            "Press R to play again",
            (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 + 80),
            color=COLOR_YELLOW,
            fontsize=20
        )

    def draw_start_screen(self, screen):
        """Draw start screen with instructions"""
        from pygame import Rect

        # Semi-transparent overlay
        screen.draw.filled_rect(
            Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT),
            (0, 0, 0, 220)
        )

        # Title
        screen.draw.text(
            "DOG CARE ADVENTURE",
            (SCREEN_WIDTH // 2 - 180, SCREEN_HEIGHT // 2 - 150),
            color=COLOR_YELLOW,
            fontsize=40
        )

        # Objective
        screen.draw.text(
            "OBJECTIVE:",
            (SCREEN_WIDTH // 2 - 300, SCREEN_HEIGHT // 2 - 70),
            color=COLOR_WHITE,
            fontsize=28
        )

        screen.draw.text(
            "Get your dog's happiness to 100",
            (SCREEN_WIDTH // 2 - 300, SCREEN_HEIGHT // 2 - 30),
            color=COLOR_GREEN,
            fontsize=22
        )

        screen.draw.text(
            "before hunger or happiness reach 0!",
            (SCREEN_WIDTH // 2 - 300, SCREEN_HEIGHT // 2 + 5),
            color=COLOR_RED,
            fontsize=22
        )

        # Controls
        screen.draw.text(
            "CONTROLS:",
            (SCREEN_WIDTH // 2 - 300, SCREEN_HEIGHT // 2 + 50),
            color=COLOR_WHITE,
            fontsize=24
        )

        screen.draw.text(
            "Arrow Keys / WASD - Move",
            (SCREEN_WIDTH // 2 - 300, SCREEN_HEIGHT // 2 + 85),
            color=COLOR_WHITE,
            fontsize=18
        )

        screen.draw.text(
            "E - Enter building",
            (SCREEN_WIDTH // 2 - 300, SCREEN_HEIGHT // 2 + 110),
            color=COLOR_WHITE,
            fontsize=18
        )

        screen.draw.text(
            "P - Pause",
            (SCREEN_WIDTH // 2 - 300, SCREEN_HEIGHT // 2 + 135),
            color=COLOR_WHITE,
            fontsize=18
        )

        # Start instruction
        screen.draw.text(
            "Press SPACE to start",
            (SCREEN_WIDTH // 2 - 120, SCREEN_HEIGHT // 2 + 180),
            color=COLOR_YELLOW,
            fontsize=24
        )
