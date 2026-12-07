"""Run every day's solutions on provided canonical examples."""

import importlib
import io
from pathlib import Path

import pytest

ROOT = Path(__file__).parent
EXAMPLE_HEADER = "=== "


def load_examples(path: Path) -> list[tuple[str, str]]:
    """Read canonical test examples written in expected format.

    Every example starts with an '=== <expected answer>' header, and is
    followed by the corresponding example input.

    Args:
        path (Path): Path of the examples file to read.

    Returns:
        list[tuple[str, str]]: One (example input, expected answer) tuple per example.
    """
    if not path.exists():
        return []

    examples = []
    for block in path.read_text().split(EXAMPLE_HEADER)[1:]:
        expected, _, example = block.partition("\n")
        examples += [(example.rstrip("\n"), expected.strip())]

    return examples


def collect_cases() -> list[pytest.ParameterSet]:
    """Build one test case for every puzzle example of every solved day.

    Scans the repository for day folders in the form of <year>/Day<N>/solution.py
    and reads each day's examples_p1.txt and examples_p2.txt.

    Every case is named per the pattern <year>_Day<N>_p<part>_<example number>,
    so a single day or part can be selected, e.g. pytest -k "Day2_ and p2".

    Returns:
        list[pytest.ParameterSet]: Collected parameter sets, one per example,
            in path and part order. A single set is in the form of:
            (solution module name, part, example input, expected answer)
    """
    cases = []
    for solution_path in sorted(ROOT.glob("*/Day*/solution.py")):
        day_dir = solution_path.parent
        module = ".".join([*day_dir.relative_to(ROOT).parts, "solution"])
        for part in (1, 2):
            examples = load_examples(day_dir / f"examples_p{part}.txt")
            for number, (example, expected) in enumerate(examples, start=1):
                cases += [
                    pytest.param(
                        module,
                        part,
                        example,
                        expected,
                        id=f"{day_dir.parent.name}_{day_dir.name}_p{part}_{number}",
                    )
                ]

    return cases


@pytest.mark.parametrize(("module", "part", "example", "expected"), collect_cases())
def test_example(module: str, part: int, example: str, expected: str) -> None:
    """Ensure the day's solution gives the expected answer for the example.

    Every day's solution module must provide a parse and a solve function.
    Parse reads the example text as a stream, solve returns part 1 and part 2
    answers of the puzzle as a tuple.

    Args:
        module (str): Import name of the day's solution module.
        part (int): Puzzle part the example belongs to, 1 or 2.
        example (str): Example input from the day's examples file.
        expected (str): Expected answer for the example compared as text.

    Returns:
        None
    """
    print(f"Example:\n{example}\nExpected: {expected}")
    solution = importlib.import_module(module)
    data = solution.parse(io.StringIO(example))
    assert str(solution.solve(data)[part - 1]) == expected
