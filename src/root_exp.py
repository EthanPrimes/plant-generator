"""
Testing root generation.
"""
from dataclasses import dataclass
from random import random
from time import sleep

STRETCH = 5

@dataclass
class Cell:
    char: str
    # Tracks probability of root growing in any of the 5 directions.
    directions: list

def display(plant):
    # Getting window bounds
    all_x = [x for x, _ in plant.keys()]
    all_y = [y for _, y in plant.keys()]
    min_x, max_x = min(all_x) - STRETCH, max(all_x) + STRETCH
    min_y, max_y = min(all_y) - STRETCH, max(all_y) + STRETCH

    # Building the output and displaying it
    output = [[" " for _ in range(max_x - min_x)] for _ in range(max_y - min_y)]
    for (x, y), cell in plant.items():
        output[y + STRETCH][x + STRETCH] = cell.char

    output_string = ""
    for row in output:
        output_string += "".join(row)
        output_string += "\n"

    # Eliminate last line break
    output_string = output_string[:-1]
    output_string = output_string[::-1]
    print(output_string)


def update_plant(plant):
    """
    Updates a plant 1 tick.
    """
    chars = "-/|\\-"
    new_items = dict()
    for (x, y), cell in plant.items():
        for i, prob in enumerate(cell.directions):
            # Determine if root grows in certain direction
            if random() < prob:
                new_items[(x - (i < 2) + (i > 2), y - (i%4 != 0))] = Cell(chars[i], cell.directions)

    plant = plant | new_items
    return plant


if __name__ == "__main__":
    seed = Cell("#", [1/16, 1/16, 1/4, 1/16, 1/16])
    plant = {(0, 0): seed}
    while True:
        display(plant)
        sleep(1)
        plant = update_plant(plant)  # Pass by reference
