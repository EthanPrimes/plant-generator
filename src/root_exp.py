"""
Testing root generation.
"""
from dataclasses import dataclass
from itertools import product
from random import random
from time import sleep

STRETCH = 5
ROOT = "root"
SHOOT = "shoot"


@dataclass
class Cell:
    char: str  # ASCII character
    # cell_type: str  # ROOT, SHOOT
    # Tracks probability of cell growing in any of the 8 directions
    directions: dict
    color: str = "BROWN"


class Plant:
    """
    Stores a colleciton of Cells.
    """
    def __init__(self, cells):
        """
        `cells` should be a dict mapping each (x, y) to a cell.
        """
        self.cells = cells

    # Refactoring update_plant to use a dict mapping relative positions to probabilities
    def update_plant(self):
        """
        Experimenting with plant updating.
        """
        chars = "-/|\\-"
        D = [-1, 0, 1]
        new_cells = dict()
        for (x, y), cell in self.cells.items():
            for dx, dy in product(D, D):
                # TODO: Fix this mess
                if self._is_available(x+dx, y+dy) and random() <= self.cells[(x, y)].directions.get((dx, dy), 0):
                    char = "#"
                    new_cells[(x+dx, y+dy)] = Cell(char, cell.directions)

        self.cells = self.cells | new_cells

    def _is_available(self, x, y):
        """
        Determines if a cell can grow in position (x, y).
        """
        cell = self.cells.get((x, y), None)
        return cell is None


def display(plant):
    # Getting window bounds
    all_x = [x for x, _ in plant.cells.keys()]
    all_y = [y for _, y in plant.cells.keys()]
    min_x, max_x = min(all_x) - STRETCH, max(all_x) + STRETCH
    min_y, max_y = min(all_y) - STRETCH, max(all_y) + STRETCH

    # Building the output and displaying it
    output = [[" " for _ in range(max_x - min_x)] for _ in range(max_y - min_y)]
    for (x, y), cell in plant.cells.items():
        output[y + STRETCH][x + STRETCH] = cell.char

    output_string = ""
    for row in output:
        output_string += "".join(row)
        output_string += "\n"

    # Eliminate last line break
    output_string = output_string[:-1]
    output_string = output_string[::-1]
    print(output_string)


if __name__ == "__main__":
    # Make a function to generate random cells / plants / seeds
    # Here, "seed" refers to a plant with only one piece
    distro = {
        (-1, 0): 1/16,
        (-1, -1): 1/5,
        (0, -1): 1/2,
        (1, -1): 1/5,
        (1, 0): 1/16,
    }
    seed = Cell("#", distro)
    plant = Plant({(0, 0): seed})
    while True:
        display(plant)
        sleep(1)
        plant.update_plant()  # Pass by reference
