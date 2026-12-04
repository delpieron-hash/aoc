# Part 1: It seems that google failed to account for cases where there is only one digit present that is both the first and the last
# Part 2: This code is a complete mess

### CODE FROM GOOGLE BARD
import re


# Part one
def get_calibration_value(line):
    pattern = re.compile(r"(\d)\w+(\d)")
    match = pattern.match(line)
    if match:
        return int(match.group(1)) * 10 + int(match.group(2))
    else:
        return 0


def get_calibration_sum(calibration_lines):
    calibration_sum = 0
    for line in calibration_lines:
        calibration_sum += get_calibration_value(line)
    return calibration_sum


# Part two
NUMBER_MAP = {
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
}


def get_calibration_value_part2(line):
    pattern = re.compile(
        r"([0-9onetwothreefourfivesixseveneightnine]?)\w+([0-9onetwothreefourfivesixseveneightnine]?)"
    )
    match = pattern.match(line)
    if match:
        first_digit = match.group(1)
        if not first_digit.isdigit():
            first_digit = int(NUMBER_MAP[first_digit])
        last_digit = match.group(2)
        if not last_digit.isdigit():
            last_digit = int(NUMBER_MAP[last_digit])
        return first_digit * 10 + last_digit
    else:
        return 0


def get_calibration_sum_part2(calibration_lines):
    calibration_sum = 0
    for line in calibration_lines:
        calibration_sum += get_calibration_value_part2(line)
    return calibration_sum


# code from me
INPUT_FILE = "advent_of_code_2023_day1_input.txt"


def read_inputs():
    """Read instruction inputs from file"""

    with open(file=INPUT_FILE, mode="r", encoding="utf-8", newline="") as f:
        instructions = [line.strip() for line in f]

    return instructions


def main():
    instructions = read_inputs()
    total = get_calibration_sum(instructions)
    print(total)


def test():
    instructions = read_inputs()

    for i in range(15):
        print(f"{instructions[i]} -> {get_calibration_sum_part2([instructions[i]])}")


if __name__ == "__main__":
    # main()
    test()
