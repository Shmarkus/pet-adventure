"""
Locations Package
=================
Import all location classes here.
"""

from locations.home import Home
from locations.food_store import FoodStore
from locations.toy_store import ToyStore
from locations.park import Park
from locations.chore_house import ChoreHouse
from locations.library import Library
from locations.school import School
from locations.cafe import Cafe
from locations.empty_building import EmptyBuilding

# ⭐ When you add a new location, import it here!
# from locations.vet_clinic import VetClinic

__all__ = [
    'Home',
    'FoodStore',
    'ToyStore',
    'Park',
    'ChoreHouse',
    'Library',
    'School',
    'Cafe',
    'EmptyBuilding',
]
