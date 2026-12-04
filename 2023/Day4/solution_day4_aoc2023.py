import logging
import re
from pathlib import Path
from typing import List, Optional

logger = logging.getLogger(__name__)

INPUT_FILE = "input_day4_aoc2023.txt"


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


class Card:
    def __init__(self, card_id: int, target_nums: List[int], played_nums: List[int]):
        self.card_id = card_id
        self.card_count = 1
        self.target_nums = set(target_nums)
        self.played_nums = set(played_nums)

    @property
    def reward(self) -> Optional[List[int]]:
        """Return new card indices won by this one"""

        if not (win_count := len(self.target_nums & self.played_nums)):
            return None

        won_cards = list(range(self.card_id, self.card_id + win_count))

        return won_cards * self.card_count

    @property
    def score(self) -> int:
        """Score winners and return points"""

        if wins := len(self.target_nums & self.played_nums):
            return pow(2, wins - 1)

        return 0


def parse_id(name: str) -> Optional[int]:
    """Retrieve id from game info"""

    pattern = re.compile(pattern=r"Card\s+(\d+)")

    match = pattern.match(string=name)

    if match:
        card_id = int(match.group(1))
        return card_id


def process_cards(card_log: str) -> Card:
    """Return a Card instance based on the string log provided"""

    name, cardinfo = card_log.split(sep=": ")
    target_info, played_info = cardinfo.split(sep="| ")

    card_id = parse_id(name)

    num_pattern = re.compile(r"\d+")
    target_nums = num_pattern.findall(string=target_info)
    played_nums = num_pattern.findall(string=played_info)

    card = Card(card_id=card_id, target_nums=target_nums, played_nums=played_nums)

    return card


def process_rewards(cards: List[Card]) -> None:
    """Calculate earnings and award new cards"""

    for card in cards:
        if rewards := card.reward:
            for card_id in rewards:
                try:
                    cards[card_id].card_count += 1
                except IndexError:
                    logger.debug(f"There is no card {card_id} to win")


def main():
    """Run script"""

    inputs = read_inputs()

    cards: List[Card] = [process_cards(card_log) for card_log in inputs]

    process_rewards(cards)

    p1 = sum(card.score for card in cards)
    p2 = sum(card.card_count for card in cards)

    print(f"Problem 1: {p1}")
    print(f"Problem 2: {p2}")


if __name__ == "__main__":
    main()
