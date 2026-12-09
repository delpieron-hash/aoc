"""
Advent of Code 2026
Day 5

Full problem: https://adventofcode.com/2026/day/5

A: Sum every distinct reachable number from 0 in at most 3 button presses.

B: Sum every distinct reachable 1-4 digit number from 0 in any number of button presses.
"""

from collections.abc import Callable
from typing import TextIO

from aoc_helpers import run


class OpCreator:
    """Namespace of microwave button operations."""

    @staticmethod
    def octalize(value: int) -> int:
        """Replace value with the digits of its octal representation."""
        return int(oct(value)[2:])

    @staticmethod
    def remove_right(value: int) -> int:
        """Drop the rightmost digit."""
        return value // 10

    @staticmethod
    def create_append(term: int) -> Callable[[int], int]:
        """Create a function appending a given number to the right of a value."""

        def append_value(value: int) -> int:
            # String concat handles multi-digit terms.
            return int(f"{value}{term}")

        return append_value

    @staticmethod
    def create_multiply(factor: int) -> Callable[[int], int]:
        """Create a function returning multiplication of value by given factor."""

        def multiply(value: int) -> int:
            return value * factor

        return multiply

    @staticmethod
    def create_divide(divisor: int) -> Callable[[int], int]:
        """Create a function returning rounded-down division of value by divisor."""

        def divide(value: int) -> int:
            return value // divisor

        return divide

    @staticmethod
    def create_replace(old: int, new: int) -> Callable[[int], int]:
        """Create a function replacing every occurrence of old with new in value."""

        def replace_digits(value: int) -> int:
            return int(str(value).replace(str(old), str(new)))

        return replace_digits


def parse(text: TextIO) -> list[str]:
    """Parse the special buttons as specified in the first line of input.

    Args:
        text (TextIO): Puzzle input stream with buttons on first line.

    Returns:
        list[str]: Bracketed button labels, e.g. [*9] or [1->9].
    """
    return text.readline().split()


def convert_btns_to_operations(btn_texts: list[str]) -> set[Callable[[int], int]]:
    """Read and transform button texts into executable numeric functions.

    Args:
        btn_texts (list[str]): Puzzle input button texts.

    Returns:
        set[Callable[[int], int]]: Number transformation functions as a set.

    Raises:
        ValueError: On unprocessable button text input.
    """
    operations: set[Callable[[int], int]] = set()

    for btn in btn_texts:
        clean_item = btn.strip("[]")
        match clean_item.split("->"):
            case ["bksp"]:
                op = OpCreator.remove_right
            case ["oct"]:
                op = OpCreator.octalize
            case [old, new]:
                op = OpCreator.create_replace(int(old), int(new))
            case [token] if token.startswith("*"):
                op = OpCreator.create_multiply(int(token.removeprefix("*")))
            case [token] if token.startswith("/"):
                op = OpCreator.create_divide(int(token.removeprefix("/")))
            case [token] if token.isdecimal():
                op = OpCreator.create_append(int(token))
            case _:
                raise ValueError(f"Unknown button: {btn}")

        operations.add(op)

    return operations


def solve(button_labels: list[str]) -> tuple[int, int]:
    """Solve both parts of the puzzle for the provided fancy buttons.

    Args:
        button_labels (list[str]): Puzzle input button labels.

    Returns:
        tuple[int, int]: Part 1 and 2 solutions packed as a tuple.
    """
    operations = convert_btns_to_operations(button_labels)

    # Problem 1
    p1_cooktimes = {0}
    p1_new = {0}
    for _ in range(3):
        p1_new = {*map(op, p1_new) for op in operations} - p1_cooktimes
        p1_cooktimes |= p1_new

    # Problem 2
    p2_cooktimes = {0}
    p2_new = {0}
    while p2_new:
        p2_new = {
            y for op in operations for x in p2_new if (y := op(x)) <= 9999
        } - p2_cooktimes
        p2_cooktimes |= p2_new

    return sum(p1_cooktimes), sum(p2_cooktimes)


if __name__ == "__main__":
    run(__file__, parse, solve)
