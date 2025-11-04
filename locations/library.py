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
import time


class Library(Building):
    """Library location - Borrow books for quests!"""

    def __init__(self):
        super().__init__(
            name="Library",
            tile_x=7,
            tile_y=5,
            color=(139, 90, 43),  # Brown (like old books)
            entrance_side='south'
        )
        self.last_borrow_time = 0

    def enter(self, game):
        """Enter library - borrow books for chores"""
        menu = Menu("LIBRARY")

        def borrow_book():
            current_time = time.time()
            time_since_borrow = current_time - self.last_borrow_time

            if time_since_borrow < BORROW_BOOK_COOLDOWN:
                remaining = int(BORROW_BOOK_COOLDOWN - time_since_borrow)
                game.show_message(f"Librarian is busy! Wait {remaining}s")
                return

            game.book_count += 1
            self.last_borrow_time = current_time
            game.show_message("Borrowed a book!")

        menu.add_option("Borrow book (free)", borrow_book)

        menu.show()
        game.current_menu = menu
