from pathlib import Path
from typing import List

INPUT_FILE = "input_day11_aoc2023.txt"
OUTPUT_FILE = "output_day11_aoc2023.txt"
EMPTY_SPACE = "."
GALAXY = "#"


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


def write_to_file(inputs: List[str]) -> None:
    """Read inputs from file"""

    with open(
        file=Path(__file__).parent / OUTPUT_FILE,
        mode="w",
        encoding="utf-8",
        newline="",
    ) as f:
        for row in inputs:
            f.write(f"{row}\n")


def is_empty_row(row: str) -> bool:
    """Check if input string contains no galaxy"""
    return GALAXY not in row


def insert_empty_row(row_idx: int, src: List[str], count: int = 1) -> None:
    """Insert empty row to 2D array at set index"""

    empty_row = "".join([EMPTY_SPACE for i in range(len(src[0]))])
    for _ in range(count):
        src.insert(row_idx, empty_row)


def is_empty_col(col_idx: int, src: List[str]) -> bool:
    """Check if inputs at column id contain no galaxy"""
    for row in src:
        if row[col_idx] == GALAXY:
            return False
    return True


def insert_empty_col(col_idx: int, src: List[str], count: int = 1) -> List[str]:
    """Insert empty column to 2D array at set index"""

    new_dataset = []
    for row in src:
        chars = [char for char in row]
        for _ in range(count):
            chars.insert(col_idx, EMPTY_SPACE)
        new_row = "".join(chars)
        new_dataset.append(new_row)

    return new_dataset


def expand_empty_space(inputs: List[str], insertion_count: int) -> List[str]:
    """Duplicate empty rows and columns to simulate selective expansion"""

    empty_row_ids = [idx for idx, row in enumerate(inputs) if is_empty_row(row=row)]
    empty_col_ids = [
        i for i in range(len(inputs[0])) if is_empty_col(col_idx=i, src=inputs)
    ]

    for row_expansion_idx in empty_row_ids[::-1]:
        insert_empty_row(row_idx=row_expansion_idx, src=inputs, count=insertion_count)

    for col_expansion_idx in empty_col_ids[::-1]:
        inputs = insert_empty_col(
            col_idx=col_expansion_idx, src=inputs, count=insertion_count
        )

    return inputs


class Galaxy:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"G({self.x},{self.y})"

    def calculate_distance(self, other: "Galaxy") -> int:
        """Return the grid-like distance between two object coordinates"""
        return abs(self.x - other.x) + abs(self.y - other.y)

    def sum_all_distances(self, others: List["Galaxy"]) -> int:
        """Return the sum of all distances compared to other galaxies"""
        return sum(self.calculate_distance(other=galaxy) for galaxy in others)


def get_galaxies(space: List[str]) -> List[Galaxy]:
    """Find galaxy symbols and return their position"""
    galaxies = []
    for row_idx, row in enumerate(space):
        for col_idx, char in enumerate(row):
            if char == GALAXY:
                found_galaxy = Galaxy(x=row_idx, y=col_idx)
                galaxies.append(found_galaxy)
    return galaxies


def insert_and_count_distances(expansion_rate: int) -> int:
    """Calculate distances between all galaxies pursuant to expansion rate"""

    inputs = read_inputs()
    expanded_space = expand_empty_space(inputs=inputs, insertion_count=expansion_rate)

    galaxies = get_galaxies(space=expanded_space)

    all_distance_sums = [g.sum_all_distances(others=galaxies) for g in galaxies]

    return sum(all_distance_sums) // 2


def main() -> None:
    """Run script"""

    p1 = insert_and_count_distances(expansion_rate=1)

    increase_rate = insert_and_count_distances(expansion_rate=2) - p1

    p2 = p1 + (999998 * increase_rate)

    print(f"Problem 1: {p1}")
    print(f"Problem 2: {p2}")


if __name__ == "__main__":
    main()
