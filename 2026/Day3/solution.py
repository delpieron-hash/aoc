"""
Advent of Code 2026
Day 3

Full problem: https://adventofcode.com/2026/day/3

A: Count grid-aligned squares on the forest map that have a tree at each corner.

B: Count squares having a tree at each corner at any rotation.
"""

import itertools
from collections.abc import Sequence
from typing import TextIO

from aoc_helpers import read_lines, run


def parse(text: TextIO) -> list[str]:
    """Parse the forest map from the puzzle input.

    Each character represents a tile of the forest. '#' marks trees, '.' open ground.

    Args:
        text (TextIO): 2D grid shaped puzzle input as a text stream.

    Returns:
        list[str]: 2D grid map as a list of strings.
    """
    return [row_match.group() for row_match in read_lines(text, pattern=r"[#.]+")]


def solve(forest_map: Sequence[str]) -> tuple[int, int]:
    """Solve both parts of the puzzle for the given forest map.

    Trees are marked by the '#' character on the map.

    Args:
        forest_map (Sequence[str]): Forest grid as rows of strings.

    Returns:
        tuple[int, int]: Part 1 and 2 solutions packed as a tuple.
    """
    tree_set = {
        (row_idx, col_idx)
        for row_idx, row in enumerate(forest_map)
        for col_idx, tile in enumerate(row)
        if tile == "#"
    }
    aligned_squares = 0
    rotated_squares = 0

    # Sorted trees keep topleft at or above topright in row order.
    for topleft, topright in itertools.combinations(sorted(tree_set), 2):
        delta_rows = topright[0] - topleft[0]
        delta_cols = topright[1] - topleft[1]

        # Count right-facing sides only to avoid duplicates.
        if delta_cols <= 0:
            continue

        bottomright = (topright[0] + delta_cols, topright[1] - delta_rows)
        bottomleft = (topleft[0] + delta_cols, topleft[1] - delta_rows)

        if bottomright in tree_set and bottomleft in tree_set:
            if delta_rows == 0:
                aligned_squares += 1
            else:
                rotated_squares += 1

    return aligned_squares, aligned_squares + rotated_squares


if __name__ == "__main__":
    run(__file__, parse, solve)
