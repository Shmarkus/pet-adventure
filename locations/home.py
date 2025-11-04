"""
Home - Player's home
====================
Where you can feed and play with your dog.
"""

from entities.building import Building
from config.settings import *
from ui.menu import Menu
import time


class Home(Building):
    """Player's home location"""

    def __init__(self):
        super().__init__(
            name="Home",
            tile_x=12,
            tile_y=5,
            color=(139, 69, 19),  # Brown (fallback if sprite missing)
            entrance_side='south',  # Enter from below (faces main road, center position)
            sprite='home'  # Use home.png sprite
        )
        self.last_play_time = 0
        self.last_feed_time = 0

    def enter(self, game):
        """Enter home - show menu"""
        menu = Menu("HOME")

        # Feed dog option
        def feed_dog():
            current_time = time.time()
            time_since_feed = current_time - self.last_feed_time

            if time_since_feed < FEED_COOLDOWN:
                remaining = int(FEED_COOLDOWN - time_since_feed)
                game.show_message(f"Dog is full! Wait {remaining}s")
                return

            if game.food_count > 0:
                game.food_count -= 1
                game.hunger.change(FOOD_RESTORE)
                self.last_feed_time = current_time
                game.show_message(f"Dog ate! +{FOOD_RESTORE} hunger")
            else:
                game.show_message("No food! Go buy some.")

        menu.add_option("Feed dog", feed_dog)

        # Play with dog option (uses one toy from inventory)
        def play_with_dog():
            current_time = time.time()
            time_since_play = current_time - self.last_play_time

            if time_since_play < PLAY_COOLDOWN:
                remaining = int(PLAY_COOLDOWN - time_since_play)
                game.show_message(f"Dog is resting! Wait {remaining}s")
                return

            if game.toy_count > 0 and len(game.toys) > 0:
                # Use the best toy (highest happiness value)
                toy_happiness = max(game.toys)
                game.toys.remove(toy_happiness)
                game.toy_count -= 1
                game.happiness.change(toy_happiness)
                self.last_play_time = current_time
                game.show_message(f"Dog played with toy! +{toy_happiness} happiness")
            else:
                game.show_message("No toys! Go buy some.")

        menu.add_option("Play with dog", play_with_dog)

        # Show menu
        menu.show()
        game.current_menu = menu
