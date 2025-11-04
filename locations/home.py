"""
Home - Player's home
====================
Where you can feed and play with your dog.
"""

from entities.building import Building
from config.settings import *
from ui.menu import Menu


class Home(Building):
    """Player's home location"""

    def __init__(self):
        super().__init__(
            name="Home",
            tile_x=12,
            tile_y=5,
            color=(139, 69, 19),  # Brown
            entrance_side='south'  # Enter from below (faces main road, center position)
        )

    def enter(self, game):
        """Enter home - show menu"""
        menu = Menu("HOME")

        # Feed dog option
        def feed_dog():
            if game.food_count > 0:
                game.food_count -= 1
                game.hunger.change(FOOD_RESTORE)
                game.show_message(f"Dog ate! +{FOOD_RESTORE} hunger")
            else:
                game.show_message("No food! Go buy some.")

        menu.add_option("Feed dog", feed_dog)

        # Play with dog option
        def play_with_dog():
            if game.toy_count > 0:
                game.happiness.change(TOY_FUN)
                game.show_message(f"Dog played! +{TOY_FUN} happiness")
            else:
                game.show_message("No toys! Go buy some.")

        menu.add_option("Play with dog", play_with_dog)

        # Show menu
        menu.show()
        game.current_menu = menu
