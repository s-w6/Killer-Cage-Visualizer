from dataclasses import dataclass, field

from combination_generator import get_combinations


@dataclass
class CombinationEntry:
    digits: tuple[int, ...]
    enabled: bool = True


@dataclass
class CageModel:

    size: int
    total: int

    pinned: bool = False

    combinations: list[CombinationEntry] = field(init=False)

    def __post_init__(self):

        self.combinations = [
            CombinationEntry(c)
            for c in get_combinations(self.size, self.total)
        ]

    @property
    def remaining(self):

        return sum(
            c.enabled
            for c in self.combinations
        )

    def toggle(self, index):

        self.combinations[index].enabled = \
            not self.combinations[index].enabled

        self.sort()

    def reset(self):

        for c in self.combinations:
            c.enabled = True

    def sort(self):

        self.combinations.sort(
            key=lambda c: not c.enabled
        )