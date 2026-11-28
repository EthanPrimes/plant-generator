from dataclasses import dataclass
from itertools import product
import random
import subprocess
from time import sleep

STRETCH = 5


@dataclass
class Cell:
    char: str
    color: tuple[int, int, int]
    # w for wood, r for root, l for leaf
    type: str
    # Tracks if a node can grow further in a given direction.
    # Direction is tracked left to right, top to bottom, so this list
    # contains 8 elements.
    directions: dict


def display(plant):
    # Getting window bounds
    all_x = [x for x, _ in plant.keys()]
    all_y = [y for _, y in plant.keys()]
    min_x, max_x = min(all_x) - STRETCH, max(all_x) + STRETCH
    min_y, max_y = min(all_y) - STRETCH, max(all_y) + STRETCH

    # Building the output and displaying it
    output = [[" " for _ in range(max_x - min_x)] for _ in range(max_y - min_y)]
    for (x, y), cell in plant.items():
        output[x + STRETCH][y + STRETCH] = cell.char

    output_string = ""
    for row in output:
        output_string += "".join(row)
        output_string += "\n"

    # Eliminate last line break
    output_string = output_string[:-1]
    print(output_string)


def update_plant(plant):
    """
    Grows a plant 1 step.
    """
    for (x, y), cell in plant:
        for i, dir in enumerate(cell.directions):
            if dir and random.random() > 0.2:
                if dir == 0:
                    dirs = ...
                    plant[x-1][y+1] = Cell("\\", (128, 128, 0), "w", dirs)
                if dir == 1:
                    print('hi')


    return plant


if __name__ == "__main__":
    dirs = {(x, y): True for x, y in product([-1, 0, 1], [-1, 0, 1]) if (x or y)}
    seed = Cell("|", (128, 128, 0), "w", dirs)
    plant = {(0, 0): seed}
    while True:
        # plant = update_plant(plant)
        subprocess.run(["clear; clear"], shell=True)
        display(plant)
        sleep(1)
