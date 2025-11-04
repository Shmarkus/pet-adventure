"""
School - Teach your dog tricks and skills
==========================================
⭐ EMPTY BUILDING - Ready for you to customize! ⭐

IDEAS FOR WHAT TO ADD:
- Teach tricks (sit, stay, roll over)
- Train obedience (improve behavior)
- Earn certificates/achievements
- Attend classes (costs money, improves stats)
- Practice mini-games

This is a TEMPLATE - you can change anything!
"""

from entities.building import Building
from config.settings import *
from ui.menu import Menu


class School(Building):
    """School location - EMPTY, ready to customize!"""

    def __init__(self):
        super().__init__(
            name="School",
            tile_x=22,
            tile_y=5,
            color=(65, 105, 225),  # Royal blue (academic feel)
            entrance_side='south'
        )

    def enter(self, game):
        """
        Enter school - show menu

        ⭐ TODO: Add your own menu options here!

        Example ideas:
        - Teach a trick (costs money, adds to tricks list)
        - Practice tricks (improve skill level)
        - Take a class (costs money, increases stats)
        - Graduate (achievement system)
        """
        menu = Menu("SCHOOL")

        # ⭐ ADD YOUR OWN OPTIONS HERE! ⭐
        # Example:
        # def teach_sit():
        #     if game.money >= 20:
        #         game.money -= 20
        #         game.show_message("Learned 'sit' trick!")
        #     else:
        #         game.show_message("Need $20 for lessons!")
        #
        # menu.add_option("Teach 'sit' ($20)", teach_sit)

        # This shows a placeholder for now
        def coming_soon():
            game.show_message("School features coming soon!")

        menu.add_option("Enroll in class (TODO)", coming_soon)

        menu.show()
        game.current_menu = menu
