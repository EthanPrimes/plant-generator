"""
Testing root generation.
"""
import dataclasses
from itertools import product
from random import random
import subprocess
from time import sleep

X_STRETCH = 2
Y_STRETCH = 2
MAX_GROWTH_AGE = 6
BROWN = [255, 127, 127]
DARK_BROWN = [127, 63, 63]
GREEN = [63, 191, 63]
END_ESCAPE_SEQUENCE = "\033[0m"
ROOT = 0
SHOOT = 1
SEED = -1


@dataclasses.dataclass
class Cell:
    char: str  # ASCII character
    cell_type: int  # ROOT, SHOOT
    # Tracks probability of cell growing in any of the 8 directions
    directions: dict = dataclasses.field(default_factory=dict)
    color: list[int] = dataclasses.field(default_factory=lambda: BROWN)
    age: int = 0
    # Add max number of splitting
    # Have directions change based on seed age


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
        D = [-1, 0, 1]
        new_cells = dict()
        for (x, y), cell in self.cells.items():
            # TODO: This logic isn't working
            # Prevent roots from growing up, shoots from growing down
            for (dx, dy), _ in cell.directions.items():
                if y < 0 and dy > 0:
                    cell.directions[(dx, dy)] = 0
                elif y > 0 and dy < 0:
                    cell.directions[(dx, dy)] = 0

            for dx, dy in product(D, D):
                # TODO: Fix this mess
                if self._is_available(x+dx, y+dy) and random() <= self.cells[(x, y)].directions.get((dx, dy), 0):
                    char = self._get_root_char(dx, dy)

                    if y+dy > 0:
                        cell_type = SHOOT
                        cell_color = GREEN
                    else:
                        cell_type = ROOT
                        cell_color = BROWN

                    new_cells[(x+dx, y+dy)] = Cell(char, cell_type, cell.directions.copy(), cell_color)

        self.cells = self.cells | new_cells

        # Update cell age, virility
        self._update_cell_age()

    def _update_cell_age(self):
        for cell in self.cells.values():
                    cell.age += 1
                    if cell.age > MAX_GROWTH_AGE:
                        cell.directions = {}
                        cell.color = DARK_BROWN

    def _is_available(self, x, y):
        """
        Determines if a cell can grow in position (x, y).
        """
        cell = self.cells.get((x, y), None)
        return cell is None

    def _get_root_char(self, dx, dy):
        """
        Return the root character that faces the appropriate direction.
        """
        if dy == 0:
            return "_"
        elif dx == 0:
            return "|"
        elif dx == dy:
            # smaller y is lower
            return "/"
        else:
            return "\\"

    def display(self):
        # Getting window bounds
        all_x = [x for x, _ in self.cells.keys()]
        all_y = [y for _, y in self.cells.keys()]

        # TODO: Keep plant at least 1 pixel away from sides
        extra_stretch = ...

        min_x, max_x = min(all_x), max(all_x)
        min_y, max_y = min(all_y), max(all_y)

        # Building the output and displaying it
        output = [[" " for _ in range(max_x - min_x + 2 * X_STRETCH)] for _ in range(max_y - min_y + 2 * Y_STRETCH)]
        for (x, y), cell in self.cells.items():
            # Building character and color
            r, g, b = cell.color
            output[y + Y_STRETCH - min_y][x + X_STRETCH - min_x] = (
                f"\033[38;2;{r};{g};{b}m"
                + cell.char
                + END_ESCAPE_SEQUENCE
            )

        output_string = ""
        # Reverse so that positive y points upwards
        for row in output[::-1]:
            output_string += "".join(row)
            output_string += "\n"

        # Eliminate last line break
        output_string = output_string[:-1]
        print(output_string)


def deactivate_cursor():
    subprocess.run(["printf", "\033[?25l"])

def reactivate_cursor():
    subprocess.run(["printf", "\033[?25h"])

def clear_screen():
    subprocess.run(["clear; clear"], shell=True)


if __name__ == "__main__":
    # TODO: Make a function to generate random cells / plants / seeds
    # Here, "seed" refers to a plant with only one piece
    distro = {
        (1, 1): 1/16,
        (-1, 1): 1/16,
        (0, 1): 1/6,
        (-1, 0): 0,
        (-1, -1): 1/4,
        (0, -1): 0,
        (1, -1): 1/4,
        (1, 0): 0,
    }
    # distro = {
    #     (0, 1): 1,
    #     (0, -1): 1,
    # }
    seed = Cell("#", SEED, distro)
    plant = Plant({(0, 0): seed})
    try:
        deactivate_cursor()
        while True:
            clear_screen()
            plant.display()
            # for (x, y), cell in plant.cells.items():
            #     print(f"({x}, {y}): {cell.directions}\n")
            sleep(1)
            plant.update_plant()
    finally:
        reactivate_cursor()
