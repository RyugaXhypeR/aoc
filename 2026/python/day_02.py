from collections.abc import Generator
from itertools import cycle
from typing import Iterator, Iterable

type AocInputT = Iterable[str]

TEST_INPUT = "roygbv"

is_final = True


def parse_input(aoc_raw_input: str) -> AocInputT:
    return aoc_raw_input.strip()


def _next_wp(wp_it: Iterator[str], wp: str) -> None:
    return sum(1 for _ in iter(lambda: next(wp_it), wp)) + 1


def part1(aoc_input: AocInputT) -> int:
    wp_it = iter(cycle('roygbv')); next(wp_it)
    return sum(_next_wp(wp_it, wp) for wp in aoc_input)

def part2(aoc_input: AocInputT) -> int:
    ranks = dict(zip('rvbgyo', range(6)))
    return part1(sorted(aoc_input, key=lambda k: ranks[k]))


def main() -> None:
    with open("../inputs/day_02.txt") as file:
        aoc_raw_input = file.read().strip()
    aoc_input = parse_input(aoc_raw_input if is_final else TEST_INPUT)

    print(part1(aoc_input))
    print(part2(aoc_input))


if __name__ == "__main__":
    main()
