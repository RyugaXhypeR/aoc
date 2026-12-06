from collections import Counter
import math
from operator import itemgetter

type AocInputT = list[int]

TEST_INPUT = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

is_final = True


def parse_input(aoc_raw_input: str) -> AocInputT:
    return [*map(int, aoc_raw_input.strip().split())]


def part1(aoc_input: AocInputT) -> int:
    return math.prod(map(itemgetter(0), Counter(aoc_input).most_common(3)))


def part2(aoc_input: AocInputT) -> int:
    return math.prod(map(itemgetter(0), Counter(aoc_input).most_common()[-3:]))


def main() -> None:
    with open("../inputs/day_01.txt") as file:
        aoc_raw_input = file.read().strip()
    aoc_input = parse_input(aoc_raw_input if is_final else TEST_INPUT)

    print(part1(aoc_input))
    print(part2(aoc_input))


if __name__ == "__main__":
    main()
