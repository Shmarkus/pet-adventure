"""
Food Store - Buy food for your dog
===================================
"""

from entities.building import Building
from config.settings import *
from ui.menu import Menu


class FoodStore(Building):
    """Food store location"""

    def __init__(self):
        super().__init__(
            name="Food Store",
            tile_x=2,
            tile_y=5,
            color=(255, 165, 0),  # Orange
            entrance_side='south'  # Enter from below
        )

    def enter(self, game):
        """Enter food store - show menu"""
        menu = Menu("FOOD STORE")

        def buy_food():
            if game.money >= FOOD_PRICE:
                if game.food_count < MAX_FOOD:
                    game.money -= FOOD_PRICE
                    game.food_count += 1
                    game.show_message(f"Bought food for ${FOOD_PRICE}!")
                else:
                    game.show_message("Inventory full!")
            else:
                game.show_message(f"Need ${FOOD_PRICE}!")

        def buy_jumbo_pack():
            if game.money >= FOOD_JUMBO_PRICE:
                if game.food_count + 5 <= MAX_FOOD:
                    game.money -= FOOD_JUMBO_PRICE
                    game.food_count += 5
                    game.show_message(f"Bought jumbo pack! +5 food for ${FOOD_JUMBO_PRICE}!")
                else:
                    space_left = MAX_FOOD - game.food_count
                    game.show_message(f"Not enough space! Need {5 - space_left} more slots")
            else:
                game.show_message(f"Need ${FOOD_JUMBO_PRICE}!")

        menu.add_option(f"Buy food (${FOOD_PRICE})", buy_food)
        menu.add_option(f"Buy jumbo pack - 5 food (${FOOD_JUMBO_PRICE})", buy_jumbo_pack)

        menu.show()
        game.current_menu = menu
