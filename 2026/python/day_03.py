from functools import reduce
from typing import Generator

type AocInputT = list[list[bool]]

TEST_INPUT = """\
#######
#######
#######
#######
#######
#######
#######
"""

is_final = True


def is_square(forest: AocInputT, p1: tuple[int, int], p2: tuple[int, int]) -> int:
    size = len(forest)

    x, y = p1
    a, b = p2

    dx = a - x
    dy = b - y

    valid_index = lambda r, c: 0 <= r < len(forest) and 0 <= c < len(forest[r])

    p, q = (x + dy, y - dx)
    r, s = (a + dy, b - dx)

    if valid_index(p, q) and valid_index(r, s):
        return forest[p][q] and forest[r][s]

    return 0


def flat_squares(forest: AocInputT, i: int) -> Generator[int, None, None]:
    trees = [j for j, is_tree in enumerate(forest[i]) if is_tree]

    for p, j in enumerate(trees):
        for q, k in enumerate(trees[p+1:]):
            yield is_square(forest, (i, j), (i, k))


def diag_squares(forest: AocInputT, i: int) -> Generator[int, None, None]:
    size = len(forest)
    trees = [j for j, is_tree in enumerate(forest[i]) if is_tree]

    for p, j in enumerate(trees):
        diags = [(q, k) for q in range(i+1, size) for k in range(j+1, size) if k < size and forest[q][k]]
        for q, k in diags:
            yield is_square(forest, (i, j), (q, k))


def parse_input(aoc_raw_input: str) -> AocInputT:
    return [[*map('#'.__eq__, line)] for line in aoc_raw_input.splitlines()]


def part1(aoc_input: AocInputT) -> int:
    return sum(
        sum(flat_squares(aoc_input, i))
        for i, row in enumerate(aoc_input)
    )


def part2(aoc_input: AocInputT) -> int:
    return sum(
        sum(flat_squares(aoc_input, i))
        + sum(diag_squares(aoc_input, i))
        for i, row in enumerate(aoc_input)
    )


def main() -> None:
    with open("../inputs/day_03.txt") as file:
        aoc_raw_input = file.read().strip()
    aoc_input = parse_input(aoc_raw_input if is_final else TEST_INPUT)

    print(part1(aoc_input))
    print(part2(aoc_input))


if __name__ == "__main__":
    main()
