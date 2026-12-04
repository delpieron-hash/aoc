import re
from functools import lru_cache
from pathlib import Path
from typing import List

INPUT_FILE = "input_day3_aoc2023.txt"

MIN_X = 0
MAX_X = 139
MIN_Y = 0
MAX_Y = 139


def read_inputs() -> List[str]:
    """Read inputs from file"""

    with open(
        file=Path(__file__).parent / INPUT_FILE,
        mode="r",
        encoding="utf-8",
        newline="",
    ) as f:
        inputs = [line.strip() for line in f]

    return inputs


INPUTS = read_inputs()

PART_NUMBERS = {}


class Cell:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"'{self.value}'->(x:{self.x},y:{self.y})"

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Cell):
            return self.x == other.x and self.y == other.y
        return False

    def __hash__(self) -> int:
        return hash(("Cell", self.x, self.y))

    @property
    def value(self) -> str:
        """Return input value at the cell position"""
        return INPUTS[self.x][self.y]

    @property
    @lru_cache(maxsize=None)
    def adjacent_cells(self) -> List[object]:
        adjacent_coordinates = [
            (self.x - 1, self.y - 1),
            (self.x - 1, self.y),
            (self.x - 1, self.y + 1),
            (self.x, self.y - 1),
            (self.x, self.y + 1),
            (self.x + 1, self.y - 1),
            (self.x + 1, self.y),
            (self.x + 1, self.y + 1),
        ]

        # Filter only valid adjacent coordinates
        valid_adjacent_cells = [
            Cell(x, y)
            for x, y in adjacent_coordinates
            if MIN_X <= x <= MAX_X and MIN_Y <= y <= MAX_Y
        ]

        return valid_adjacent_cells


class InputObject:
    def __repr__(self) -> str:
        return f"{self.value}\nAT:{self.cells}\nADJACENT:{self.adjacent_cells}"

    def add_cells(self) -> List[Cell]:
        """Create composing cells for object pursuant to object position"""

        self.cells = [
            Cell(x=self.line_no, y=line_pos)
            for line_pos in range(self.span[0], self.span[1])
        ]

    @property
    @lru_cache(maxsize=None)
    def adjacent_cells(self) -> List[Cell]:
        """Return adjacent cells for object instance"""
        unique_cells = set(
            adjacent_cell
            for cell in self.cells
            for adjacent_cell in cell.adjacent_cells
        )
        for cell in self.cells:
            unique_cells.discard(cell)

        return list(unique_cells)


class Number(InputObject):
    def __init__(self, line_no: int, number: str, span: tuple):
        self.number = number
        self.value = int(number)
        self.line_no = line_no
        self.span = span
        self.add_cells()
        self.register_part_number_cells()

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Number):
            return (
                self.value == other.value
                and self.line_no == other.line_no
                and self.span == other.span
            )
        return False

    def __hash__(self) -> int:
        return hash(("Number", self.value, self.line_no, self.span))

    @property
    @lru_cache(maxsize=None)
    def is_part_number(self) -> bool:
        """Check if not all adjacent cells are dots ('.')"""

        for adjacent_cell in self.adjacent_cells:
            if adjacent_cell.value != ".":
                return True

        return False

    def register_part_number_cells(self):
        """Add cells of part numbers to global dictionary"""

        # Not do anything if not part number
        if not self.is_part_number:
            return

        for cell in self.cells:
            PART_NUMBERS[hash(cell)] = {"value": self.value, "id": hash(self)}


class Star(InputObject):
    def __init__(self, line_no: int, span: tuple):
        self.value = "Star(*)"
        self.line_no = line_no
        self.span = span
        self.add_cells()

    @property
    def adjacent_numbers(self) -> List[int]:
        """Return values of unique adjacent part numbers"""

        adjacent_numbers = []

        for cell in self.adjacent_cells:
            # Skip non-numbers
            if not cell.value.isdigit():
                continue

            number = PART_NUMBERS.get(hash(cell), None)

            if not number:
                raise ValueError(
                    f"Something went wrong with retrieving part number for cell: {cell}"
                )

            # Check if number already in list due to other digit
            if number not in adjacent_numbers:
                adjacent_numbers.append(number)

        return [n["value"] for n in adjacent_numbers]

    @property
    def gear_ratio(self) -> int:
        """Return gear ratio for gears (exactly 2 adjacent part nums) and 0 for non-gears"""

        adjacent_numbers = self.adjacent_numbers

        if len(adjacent_numbers) == 2:
            return adjacent_numbers[0] * adjacent_numbers[1]

        return 0


def parse_numbers(lines: List[str]) -> List[Number]:
    """Return number instances found in 2 dimensional input string"""

    pattern = re.compile(r"\d+")
    numbers = []

    for idx, line in enumerate(lines):
        for match in pattern.finditer(string=line):
            number = Number(line_no=idx, number=match.group(), span=match.span())
            numbers.append(number)

    return numbers


def parse_stars(lines: List[str]) -> List[Star]:
    """Return star instances found in 2 dimensional input string"""

    pattern = re.compile(pattern=r"\*")

    stars = []
    for idx, line in enumerate(lines):
        for match in pattern.finditer(string=line):
            star = Star(line_no=idx, span=match.span())
            stars.append(star)

    return stars


def main():
    """Run script"""

    numbers = parse_numbers(INPUTS)
    stars = parse_stars(INPUTS)

    part_numbers = [n for n in numbers if n.is_part_number]
    gear_ratios = [star.gear_ratio for star in stars]

    p1 = sum(n.value for n in part_numbers)
    p2 = sum(gear_ratios)

    print(f"Problem 1: {p1}")
    print(f"Problem 2: {p2}")


if __name__ == "__main__":
    main()
