"""
Toy Store - Buy toys for your dog
==================================
"""

from entities.building import Building
from config.settings import *
from ui.menu import Menu


class ToyStore(Building):
    """Toy store location"""

    def __init__(self):
        super().__init__(
            name="Toy Store",
            tile_x=17,
            tile_y=5,
            color=(255, 192, 203),  # Pink
            entrance_side='south'  # Enter from below (faces main road)
        )

    def enter(self, game):
        """Enter toy store - show menu"""
        menu = Menu("TOY STORE")

        def buy_toy():
            if game.money >= TOY_PRICE:
                if game.toy_count < MAX_TOYS:
                    game.money -= TOY_PRICE
                    game.toy_count += 1
                    game.show_message(f"Bought toy for ${TOY_PRICE}!")
                else:
                    game.show_message("Inventory full!")
            else:
                game.show_message(f"Need ${TOY_PRICE}!")

        menu.add_option(f"Buy toy (${TOY_PRICE})", buy_toy)

        menu.show()
        game.current_menu = menu
