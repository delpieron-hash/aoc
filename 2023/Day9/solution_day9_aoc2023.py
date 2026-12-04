import re
from pathlib import Path
from typing import List

INPUT_FILE = "input_day9_aoc2023.txt"


def read_inputs() -> List[List[int]]:
    """Read inputs from file"""

    with open(
        file=Path(__file__).parent / INPUT_FILE,
        mode="r",
        encoding="utf-8",
        newline="",
    ) as f:
        inputs = [
            list(map(int, re.split(pattern=r"\s+", string=line.strip()))) for line in f
        ]

    return inputs


class Puzzle:
    def __init__(self, numbers: List[int]):
        self.numbers = numbers
        self.next = numbers[-1]
        self.previous = numbers[0]
        self.solve()

    def __repr__(self) -> str:
        return f"P:{self.previous}->{self.numbers}->N:{self.next}"

    def solve(self) -> None:
        """Solve puzzle via recursion"""
        if not self.is_all_zero() and not self.is_all_the_same():
            self.difference_puzzle = self.create_difference_puzzle()
            self.p1_solve()
            self.p2_solve()

    def p1_solve(self) -> None:
        """Find integer to add to get next element based on recursive differences"""
        self.next += self.difference_puzzle.next

    def p2_solve(self) -> None:
        """Find integer to subtract to get previous element based on recursive differences"""
        self.previous -= self.difference_puzzle.previous

    def is_all_zero(self) -> bool:
        """Check if all elements in list are 0"""
        return self.numbers.count(0) == len(self.numbers)

    def is_all_the_same(self) -> bool:
        """Check if all elements in list are the same integer"""
        return self.numbers.count(self.numbers[0]) == len(self.numbers)

    def create_difference_puzzle(self) -> "Puzzle":
        """Return new puzzle with current differences"""
        differences = [
            self.numbers[i + 1] - self.numbers[i] for i in range(len(self.numbers) - 1)
        ]
        return Puzzle(numbers=differences)


def main() -> None:
    """Run script"""

    inputs = read_inputs()

    puzzles = [Puzzle(numbers) for numbers in inputs]

    p1 = sum(puzzle.next for puzzle in puzzles)
    p2 = sum(puzzle.previous for puzzle in puzzles)

    print(f"Problem 1: {p1}")
    print(f"Problem 2: {p2}")


if __name__ == "__main__":
    main()
