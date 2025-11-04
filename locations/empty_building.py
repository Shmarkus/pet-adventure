"""
Empty Building - Your Imagination Here!
========================================
⭐ COMPLETELY BLANK BUILDING - Make it whatever you want! ⭐

THIS IS YOUR BUILDING! Ideas for what it could be:
- Vet clinic
- Grooming salon
- Pet hotel
- Playground
- Swimming pool
- Agility course
- Pet shop
- Anything you can imagine!

INSTRUCTIONS:
1. Change the name in __init__ to whatever you want
2. Change the color to match your theme
3. Add menu options in the enter() method
4. Have fun creating!
"""

from entities.building import Building
from config.settings import *
from ui.menu import Menu


class EmptyBuilding(Building):
    """
    Empty building - BLANK CANVAS!

    ⭐ TODO: Give me a purpose! ⭐
    """

    def __init__(self):
        super().__init__(
            name="???",  # ⭐ CHANGE ME! What is this building?
            tile_x=22,
            tile_y=13,
            color=(128, 128, 128),  # ⭐ CHANGE ME! Pick a color!
            entrance_side='north'
        )

    def enter(self, game):
        """
        ⭐ THIS IS WHERE YOU ADD YOUR BUILDING'S FEATURES! ⭐

        Steps to add functionality:
        1. Create a Menu with your building's name
        2. Define functions for what happens (like buy_something, play_game, etc.)
        3. Add options to the menu using menu.add_option()
        4. Show the menu

        Example template:
        ```
        menu = Menu("MY BUILDING")

        def do_something():
            game.money -= 10
            game.happiness.change(20)
            game.show_message("Did something cool!")

        menu.add_option("Do something ($10)", do_something)

        menu.show()
        game.current_menu = menu
        ```
        """
        menu = Menu("EMPTY BUILDING")

        # ⭐ ADD YOUR CODE HERE! ⭐

        def placeholder():
            game.show_message("This building is waiting for you to add features!")

        menu.add_option("Coming soon...", placeholder)

        menu.show()
        game.current_menu = menu
