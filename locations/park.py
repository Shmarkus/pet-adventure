"""
Park - Walk your dog
====================
"""

from entities.building import Building
from config.settings import *
from ui.menu import Menu


class Park(Building):
    """Park location"""

    def __init__(self):
        super().__init__(
            name="Park",
            tile_x=17,
            tile_y=13,
            color=(34, 139, 34),  # Green
            entrance_side='north'  # Enter from above (faces main road)
        )

    def enter(self, game):
        """Enter park - show menu"""
        menu = Menu("PARK")

        def walk_dog():
            if game.hunger.value >= WALK_HUNGER_COST:
                game.hunger.change(-WALK_HUNGER_COST)
                game.happiness.change(WALK_HAPPINESS)
                game.show_message(f"Nice walk! +{WALK_HAPPINESS} happiness")
            else:
                game.show_message("Dog too hungry to walk!")

        menu.add_option("Walk dog (free!)", walk_dog)

        menu.show()
        game.current_menu = menu
