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

        def buy_toy(price, happiness_value, name):
            """Helper function to buy a toy with specific quality"""
            if game.money >= price:
                if game.toy_count < MAX_TOYS:
                    game.money -= price
                    game.toy_count += 1
                    game.toys.append(happiness_value)
                    game.show_message(f"Bought {name} for ${price}! (+{happiness_value} happiness)")
                else:
                    game.show_message("Inventory full!")
            else:
                game.show_message(f"Need ${price}!")

        # Basic toy - cheap but low happiness
        menu.add_option(f"Basic toy - ${TOY_BASIC_PRICE} (+1)",
                       lambda: buy_toy(TOY_BASIC_PRICE, 1, "basic toy"))

        # Good toy - balanced
        menu.add_option(f"Good toy - ${TOY_GOOD_PRICE} (+2)",
                       lambda: buy_toy(TOY_GOOD_PRICE, 2, "good toy"))

        # Great toy - higher value
        menu.add_option(f"Great toy - ${TOY_GREAT_PRICE} (+3)",
                       lambda: buy_toy(TOY_GREAT_PRICE, 3, "great toy"))

        # Amazing toy - very good
        menu.add_option(f"Amazing toy - ${TOY_AMAZING_PRICE} (+4)",
                       lambda: buy_toy(TOY_AMAZING_PRICE, 4, "amazing toy"))

        # Premium toy - best value
        menu.add_option(f"Premium toy - ${TOY_PREMIUM_PRICE} (+5)",
                       lambda: buy_toy(TOY_PREMIUM_PRICE, 5, "premium toy"))

        menu.show()
        game.current_menu = menu
