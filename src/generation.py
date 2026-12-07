"""
Stores classes and functions related to plants and their growth.
"""

class Root:
    """
    Stores data for a root cell.
    """
    ...
    def __init__(self, char, health, color):
            self.char = char
            self.health = health
            self.color = color


class Shoot:
    """
    Stores data for a shoot cell.
    """
    def __init__(self, char, health, color):
            self.char = char
            self.health = health
            self.color = color


class Plant:
    """
    Stores a collection of Cells and nutrient information.
    """
    def __init__(self, cells, water_curr, nutrient_curr):
        """
        `cells` is a dictionary mapping (x, y) to the cell in that position
        """
        if cells is None:
            self._generate_cells()
        else:
            self.cells = cells
        self.water_curr = water_curr
        self.nutrient_curr = nutrient_curr
        self.water_max = self._water_max()
        self.nutrient_max = self._nutrient_max()

    def _water_max(self):
        ...

    def _nutrient_max(self):
        ...

    def _generate_cells(self):
        ...


class Soil:
    """
    Stores information related to the soil and its nutrients.
    """
    ...
