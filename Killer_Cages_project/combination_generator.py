from functools import lru_cache
from itertools import combinations


@lru_cache(maxsize=None)
def get_combinations(size: int, total: int):
    """
    Returns every legal Killer Sudoku combination.

    Example:
        get_combinations(2,17)

    returns

        [(8,9)]
    """

    return [
        combo
        for combo in combinations(range(1, 10), size)
        if sum(combo) == total
    ]


@lru_cache(maxsize=None)
def legal_sums(size: int):
    """
    Returns every achievable sum for a cage size.
    """

    sums = set()

    for combo in combinations(range(1, 10), size):
        sums.add(sum(combo))

    return sorted(sums)