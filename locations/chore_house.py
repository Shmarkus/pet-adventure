"""
Chore House - Do chores to earn money
======================================
"""

from entities.building import Building
from config.settings import *
from ui.menu import Menu
import time
import random


class ChoreHouse(Building):
    """Neighbor's house for doing fetch quests"""

    def __init__(self):
        super().__init__(
            name="Chores",
            tile_x=2,
            tile_y=13,
            color=(184, 134, 11),  # Dark goldenrod
            entrance_side='north'  # Enter from above (faces main road)
        )
        self.last_chore_time = 0
        self.current_quest = self._generate_quest()

    def _generate_quest(self):
        """Generate a random fetch quest"""
        quests = [
            {"type": "book", "name": "Bring me a book from the library"},
            {"type": "coffee", "name": "Get me a coffee from the cafe"},
            {"type": "food", "name": "Bring me some food from the store"},
            {"type": "toy", "name": "Bring me a toy from the toy store"},
        ]
        return random.choice(quests)

    def enter(self, game):
        """Enter chore house - complete fetch quests"""
        menu = Menu("CHORE HOUSE")

        def do_quest():
            current_time = time.time()
            time_since_chore = current_time - self.last_chore_time

            if time_since_chore < CHORE_COOLDOWN:
                remaining = int(CHORE_COOLDOWN - time_since_chore)
                game.show_message(f"Wait {remaining}s for next quest")
                return

            quest_type = self.current_quest["type"]

            # Check if player has required item
            if quest_type == "book":
                if game.book_count > 0:
                    game.book_count -= 1
                    game.money += CHORE_PAY
                    self.last_chore_time = current_time
                    self.current_quest = self._generate_quest()
                    game.show_message(f"Quest complete! Earned ${CHORE_PAY}!")
                else:
                    game.show_message("Need a book from the library!")
            elif quest_type == "coffee":
                if game.coffee_count > 0:
                    game.coffee_count -= 1
                    game.money += CHORE_PAY
                    self.last_chore_time = current_time
                    self.current_quest = self._generate_quest()
                    game.show_message(f"Quest complete! Earned ${CHORE_PAY}!")
                else:
                    game.show_message("Need coffee from the cafe!")
            elif quest_type == "food":
                if game.food_count > 0:
                    game.food_count -= 1
                    game.money += CHORE_PAY
                    self.last_chore_time = current_time
                    self.current_quest = self._generate_quest()
                    game.show_message(f"Quest complete! Earned ${CHORE_PAY}!")
                else:
                    game.show_message("Need food from the food store!")
            elif quest_type == "toy":
                if game.toy_count > 0 and len(game.toys) > 0:
                    game.toy_count -= 1
                    # Remove the cheapest toy for quest (they keep the best toys)
                    game.toys.remove(min(game.toys))
                    game.money += CHORE_PAY
                    self.last_chore_time = current_time
                    self.current_quest = self._generate_quest()
                    game.show_message(f"Quest complete! Earned ${CHORE_PAY}!")
                else:
                    game.show_message("Need a toy from the toy store!")

        # Show current quest in menu option
        menu.add_option(f"{self.current_quest['name']} (+${CHORE_PAY})", do_quest)

        menu.show()
        game.current_menu = menu
