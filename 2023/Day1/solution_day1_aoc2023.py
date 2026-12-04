import logging
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)

INPUT_FILE = "input_day1_aoc2023.txt"
SPELLED_DIGITS = [
    "zero",
    "one",
    "two",
    "three",
    "four",
    "five",
    "six",
    "seven",
    "eight",
    "nine",
]


def read_inputs():
    """Read instruction inputs from file"""

    with open(
        file=Path(__file__).parent / INPUT_FILE, mode="r", encoding="utf-8", newline=""
    ) as f:
        instructions = [line.strip() for line in f]

    return instructions


def get_first_numeric_digit(instruction: str) -> Optional[str]:
    """Retrieve the first digit of a string from left to right"""

    for char in instruction:
        if char.isdigit():
            return char

    logger.debug(f"No digit found in {instruction}")
    return None


def get_last_numeric_digit(instruction: str) -> Optional[str]:
    """Retrieve the first digit of a string from right to left"""

    for char in instruction[::-1]:
        if char.isdigit():
            return char

    logger.debug(f"No digit found in {instruction}")
    return None


def get_first_advanced_digit(instruction: str) -> Optional[str]:
    """Retrieve the first numeric or spelled out digit of a string from left to right"""

    spelled_first_positions = [
        instruction.find(spelled_digit) for spelled_digit in SPELLED_DIGITS
    ]
    first_spelled_position = -1
    first_spelled_digit = None

    for digit, position in enumerate(spelled_first_positions):
        if position >= 0 and (
            position < first_spelled_position or first_spelled_position == -1
        ):
            first_spelled_position = position
            first_spelled_digit = str(digit)

    first_numeric_digit = get_first_numeric_digit(instruction)
    first_numeric_position = instruction.find(first_numeric_digit)

    if first_spelled_position == -1:
        return first_numeric_digit

    if first_numeric_position == -1:
        return first_spelled_digit

    first_digit = (
        first_numeric_digit
        if int(first_numeric_position) < int(first_spelled_position)
        else first_spelled_digit
    )

    return first_digit


def get_last_advanced_digit(instruction: str) -> Optional[str]:
    """Retrieve the first numeric or spelled out digit of a string from right to left"""

    spelled_last_positions = [
        instruction.rfind(spelled_digit) for spelled_digit in SPELLED_DIGITS
    ]
    last_spelled_position = -1
    last_spelled_digit = None

    for digit, position in enumerate(spelled_last_positions):
        if position >= 0 and position > last_spelled_position:
            last_spelled_position = position
            last_spelled_digit = str(digit)

    last_numeric_digit = get_last_numeric_digit(instruction)
    last_numeric_position = instruction.rfind(last_numeric_digit)

    if last_spelled_position == -1:
        return last_numeric_digit

    if last_numeric_position == -1:
        return last_spelled_digit

    last_digit = (
        last_numeric_digit
        if int(last_numeric_position) > int(last_spelled_position)
        else last_spelled_digit
    )

    return last_digit


def get_simple_code(instruction: str) -> Optional[int]:
    """Return the two-digit integer hidden in the instruction string as numeric digits"""

    first_digit = get_first_numeric_digit(instruction)
    last_digit = get_last_numeric_digit(instruction)

    if not first_digit or not last_digit:
        logger.debug(f"No code retrieved from '{instruction}' due to no digits")
        return None

    code = int(f"{first_digit}{last_digit}")
    return code


def get_advanced_code(instruction: str) -> Optional[int]:
    """Return the two-digit integer hidden in the instruction string as numeric or spelled out digits"""

    first_digit = get_first_advanced_digit(instruction)
    last_digit = get_last_advanced_digit(instruction)

    if not first_digit or not last_digit:
        logger.debug(f"No code retrieved from '{instruction}' due to no digits")
        return None

    code = int(f"{first_digit}{last_digit}")
    return code


def main():
    """Run script"""
    instructions = read_inputs()

    p1codes = [get_simple_code(instruction) for instruction in instructions]
    p1 = sum(p1codes)

    p2codes = [get_advanced_code(instruction) for instruction in instructions]
    p2 = sum(p2codes)

    print(
        f"########\nProblem 1\n{len(instructions)} instructions processed with {len(p1codes)} codes.\nExample: {instructions[-1]} converted to {get_simple_code(instructions[-1])}\nResult: {p1}"
    )

    print(
        f"########\nProblem 2\n{len(instructions)} instructions processed with {len(p2codes)} codes.\nExample: {instructions[-1]} converted to {get_advanced_code(instructions[-1])}\nResult: {p2}"
    )


def test():
    instructions = read_inputs()

    for i in range(15):
        print(f"{instructions[i]} -> {get_advanced_code(instructions[i])}")


if __name__ == "__main__":
    main()
    # test()
