"""
Library - Read books and learn
===============================
⭐ EMPTY BUILDING - Ready for you to customize! ⭐

IDEAS FOR WHAT TO ADD:
- Borrow books to increase dog's happiness
- Read stories together (use stat changes)
- Learn new tricks (could track learned tricks)
- Study to earn knowledge points
- Checkout system with inventory

This is a TEMPLATE - you can change anything!
"""

from entities.building import Building
from config.settings import *
from ui.menu import Menu


class Library(Building):
    """Library location - EMPTY, ready to customize!"""

    def __init__(self):
        super().__init__(
            name="Library",
            tile_x=9,
            tile_y=5,
            color=(139, 90, 43),  # Brown (like old books)
            entrance_side='south'
        )

    def enter(self, game):
        """
        Enter library - show menu

        ⭐ TODO: Add your own menu options here!

        Example ideas:
        - Read a book (increase happiness)
        - Borrow a book (add to inventory)
        - Return a book (remove from inventory, get reward)
        - Study (spend time to increase stats)
        """
        menu = Menu("LIBRARY")

        # ⭐ ADD YOUR OWN OPTIONS HERE! ⭐
        # Example:
        # def read_book():
        #     game.happiness.change(10)
        #     game.show_message("Read a great book! +10 happiness")
        #
        # menu.add_option("Read a book", read_book)

        # This shows a placeholder for now
        def coming_soon():
            game.show_message("Library features coming soon!")

        menu.add_option("Browse books (TODO)", coming_soon)

        menu.show()
        game.current_menu = menu
