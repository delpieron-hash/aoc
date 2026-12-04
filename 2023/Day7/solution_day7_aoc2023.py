import re
from collections import Counter
from pathlib import Path
from typing import List, Optional

INPUT_FILE = "input_day7_aoc2023.txt"

P1_CARD_VALUES = {
    "2": 1,
    "3": 2,
    "4": 3,
    "5": 4,
    "6": 5,
    "7": 6,
    "8": 7,
    "9": 8,
    "T": 9,
    "J": 10,
    "Q": 11,
    "K": 12,
    "A": 13,
}

P2_CARD_VALUES = {
    "J": 1,
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "T": 10,
    "Q": 11,
    "K": 12,
    "A": 13,
}

HAND_RANKS = {
    "High-card": 1,
    "One-pair": 2,
    "Two-pair": 3,
    "Three-of-a-kind": 4,
    "Full-house": 5,
    "Four-of-a-kind": 6,
    "Five-of-a-kind": 7,
}


class Card:
    def __init__(self, text: str):
        self.text = text
        self.p1value: int = P1_CARD_VALUES.get(text, 0)
        self.p2value: int = P2_CARD_VALUES.get(text, 0)

    def __repr__(self) -> str:
        return f"{self.text}"

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Card):
            return (
                self.p1value == other.p1value
                and self.p2value == other.p2value
                and self.text == other.text
            )
        return False

    def __hash__(self) -> int:
        return hash(("Card", self.text, self.p1value))


class Hand:
    joker = Card("J")

    def __init__(self, hand: str, bid: str):
        self.hand = hand
        self.bid = int(bid)
        self.cards = [Card(text=card) for card in hand]
        self.p1_rank_hand()
        self.p2_rank_hand()

    def __repr__(self) -> str:
        return f"H:{self.hand},C:{self.cards},P1_R:{self.p1_rank},P2_R:{self.p2_rank}"

    def p1_rank_hand(self):
        """Evaluate hand strength"""

        card_counts = Counter(self.cards).most_common()
        card_group_count = len(card_counts)
        most_common_card_count = card_counts[0][1]

        if card_group_count == 1:
            self.p1_rank = "Five-of-a-kind"
        elif card_group_count == 2:
            if most_common_card_count == 4:
                self.p1_rank = "Four-of-a-kind"
            elif most_common_card_count == 3:
                self.p1_rank = "Full-house"
        elif card_group_count == 3:
            if most_common_card_count == 3:
                self.p1_rank = "Three-of-a-kind"
            elif most_common_card_count == 2:
                self.p1_rank = "Two-pair"
        elif card_group_count == 4:
            self.p1_rank = "One-pair"
        else:
            self.p1_rank = "High-card"

        self.p1_strength = HAND_RANKS.get(self.p1_rank, 1)

    def p2_rank_hand(self):
        """Evaluate hand strength with jokers"""

        counter = Counter(self.cards)

        if Hand.joker not in counter:
            self.p2_rank = self.p1_rank
            self.p2_strength = self.p1_strength
            return

        joker_count = counter.pop(Hand.joker)

        if joker_count == 5:
            self.p2_rank = "Five-of-a-kind"
            self.p2_strength = HAND_RANKS.get(self.p2_rank, 1)
            return

        card_counts = counter.most_common()
        card_group_count = len(card_counts)
        most_common_card_count = card_counts[0][1] + joker_count

        if card_group_count == 1:
            self.p2_rank = "Five-of-a-kind"
        elif card_group_count == 2:
            if most_common_card_count == 4:
                self.p2_rank = "Four-of-a-kind"
            elif most_common_card_count == 3:
                self.p2_rank = "Full-house"
        elif card_group_count == 3:
            # ? Two pair check not required, not possible with jokers
            self.p2_rank = "Three-of-a-kind"
        elif card_group_count == 4:
            # ? High card check not required, not possible with jokers
            self.p2_rank = "One-pair"

        self.p2_strength = HAND_RANKS.get(self.p2_rank, 1)


def parse_hand(line: str) -> Optional[Hand]:
    """Return Hand istance from input string"""

    pattern = re.compile(r"(\w+)\s*(\d+)")

    if hand_info := pattern.match(string=line):
        hand = hand_info.group(1)
        bid = hand_info.group(2)
        return Hand(hand=hand, bid=bid)

    raise ValueError


def read_hand_inputs() -> List[Hand]:
    """Read inputs from file"""

    with open(
        file=Path(__file__).parent / INPUT_FILE,
        mode="r",
        encoding="utf-8",
        newline="",
    ) as f:
        inputs = [parse_hand(line.strip()) for line in f]

    return inputs


def main():
    """Run script"""

    hands: List[Hand] = read_hand_inputs()

    p1_sorted_hands = sorted(
        hands,
        key=lambda x: (
            x.p1_strength,
            x.cards[0].p1value,
            x.cards[1].p1value,
            x.cards[2].p1value,
            x.cards[3].p1value,
            x.cards[4].p1value,
        ),
    )
    p1_winnings = [(i + 1) * p1_sorted_hands[i].bid for i in range(len(hands))]

    p2_sorted_hands = sorted(
        hands,
        key=lambda x: (
            x.p2_strength,
            x.cards[0].p2value,
            x.cards[1].p2value,
            x.cards[2].p2value,
            x.cards[3].p2value,
            x.cards[4].p2value,
        ),
    )
    p2_winnings = [(i + 1) * p2_sorted_hands[i].bid for i in range(len(hands))]

    p1 = sum(p1_winnings)
    p2 = sum(p2_winnings)

    print(f"Problem 1: {p1}")
    print(f"Problem 2: {p2}")


if __name__ == "__main__":
    main()
