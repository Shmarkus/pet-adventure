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


class Cafe(Building):
    """Cafe location - EMPTY, ready to customize!"""

    def __init__(self):
        super().__init__(
            name="Cafe",
            tile_x=9,
            tile_y=13,
            color=(160, 82, 45),  # Sienna brown (coffee color)
            entrance_side='north'
        )

    def enter(self, game):
        """
        Enter cafe - show menu

        ⭐ TODO: Add your own menu options here!

        Example ideas:
        - Buy a treat (costs money, increases happiness)
        - Order puppuccino (special drink)
        - Socialize (meet other dogs, increase happiness)
        - Relax (wait time, restore stats slowly)
        """
        menu = Menu("CAFE")

        # ⭐ ADD YOUR OWN OPTIONS HERE! ⭐
        # Example:
        # def buy_treat():
        #     if game.money >= 15:
        #         game.money -= 15
        #         game.hunger.change(20)
        #         game.happiness.change(10)
        #         game.show_message("Yummy treat! +20 hunger, +10 happiness")
        #     else:
        #         game.show_message("Need $15!")
        #
        # menu.add_option("Buy treat ($15)", buy_treat)

        # This shows a placeholder for now
        def coming_soon():
            game.show_message("Cafe features coming soon!")

        menu.add_option("Order (TODO)", coming_soon)

        menu.show()
        game.current_menu = menu
