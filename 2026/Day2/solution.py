"""
Advent of Code 2026
Day 2

Full problem: https://adventofcode.com/2026/day/2

A: Calculate the total distance travelled by a robot on a track of
endlessly repeating colored waypoints.

B: Calculate the maximum total travel distance possible by rearranging instructions.
"""

from enum import IntEnum
from itertools import pairwise
from typing import TextIO

from aoc_helpers import read_line, run


class ColorWaypoint(IntEnum):
    """Waypoint colors valued by their position in the repeating track."""

    o = 1
    y = 2
    g = 3
    b = 4
    v = 5
    r = 6


def get_distance(start: ColorWaypoint, end: ColorWaypoint) -> int:
    """Calculate the distance between two color waypoints.

    Args:
        start (ColorWaypoint): Color waypoint to start calculation from.
        end (ColorWaypoint): Color waypoint to get to after calculation.

    Returns:
        int: Distance from starting waypoint to end waypoint.
    """

    return end - start if end > start else end + 6 - start


def parse(text: TextIO) -> str:
    """Parse the series of instructions from the first line of the puzzle input.

    Each letter is the first letter of a waypoint color the robot must move to.

    Args:
        text (TextIO): Puzzle input as a text stream.

    Returns:
        str: Series of instructions as a string.
    """
    return read_line(text, pattern=r"[roygbv]+").group()


def solve(instructions: str) -> tuple[int, int]:
    """Solve both parts of the puzzle for a fixed series of instructions.

    Args:
        instructions (str): Series of instructions as a string.

    Returns:
        tuple[int, int]: Part 1 and 2 solutions packed as a tuple.
    """
    start = ColorWaypoint.r

    # Problem 1
    colored_path = [ColorWaypoint[letter] for letter in instructions]
    distance = sum(get_distance(a, b) for a, b in pairwise([start] + colored_path))

    # Problem 2
    # Red starts and has the highest value, hence a descending color value order is
    # the same as always taking the farthest move from current color.
    max_colored_path = sorted([start] + colored_path, reverse=True)
    max_distance = sum(get_distance(a, b) for a, b in pairwise(max_colored_path))

    return distance, max_distance


if __name__ == "__main__":
    run(__file__, parse, solve)
