"""
Cafe - Relax and socialize with other dogs
===========================================
⭐ EMPTY BUILDING - Ready for you to customize! ⭐

IDEAS FOR WHAT TO ADD:
- Buy special treats (better than regular food)
- Meet other dogs (socialize for happiness)
- Order drinks (water, puppuccino, etc.)
- Sit and relax (restore stats over time)
- Play with cafe toys

This is a TEMPLATE - you can change anything!
"""

from entities.building import Building
from config.settings import *
from ui.menu import Menu
import time


class Cafe(Building):
    """Cafe location - Get coffee for quests!"""

    def __init__(self):
        super().__init__(
            name="Cafe",
            tile_x=7,
            tile_y=13,
            color=(160, 82, 45),  # Sienna brown (coffee color)
            entrance_side='north'
        )
        self.last_coffee_time = 0

    def enter(self, game):
        """Enter cafe - get coffee for chores"""
        menu = Menu("CAFE")

        def get_coffee():
            current_time = time.time()
            time_since_coffee = current_time - self.last_coffee_time

            if time_since_coffee < GET_COFFEE_COOLDOWN:
                remaining = int(GET_COFFEE_COOLDOWN - time_since_coffee)
                game.show_message(f"Barista is busy! Wait {remaining}s")
                return

            game.coffee_count += 1
            self.last_coffee_time = current_time
            game.show_message("Got a coffee!")

        menu.add_option("Get coffee (free)", get_coffee)

        menu.show()
        game.current_menu = menu
