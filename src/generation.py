"""
Stores classes and functions related to plants and their growth.
"""

class Cell:
    """
    Stores data related to one plant cell / character.
    """
    def __init__(self, char, health):
        self.char = char
        self.health = health


class Plant:
    """
    Stores a collection of Cells and nutrient information.
    """
    def __init__(self, cells, water_curr, nutrient_curr):
        self.cells = cells
        self.water_curr = water_curr
        self.nutrient_curr = nutrient_curr
        self.water_max = self._water_max()
        self.nutrient_max = self._nutrient_max()

    def _water_max(self):
        ...

    def _nutrient_max(self):
        ...


class Soil:
    """
    Stores information related to the soil and its nutrients.
    """
    ...