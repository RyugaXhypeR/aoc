type AocInputT = tuple[str, int, int]

TEST_INPUT = """\
Seed: abcde
Password start: 60
Password length: 8
"""

is_final = False


def parse_input(aoc_raw_input: str) -> AocInputT:
    seed, start, stop = (x.split(": ")[1] for x in aoc_raw_input.splitlines())
    return seed, int(start), int(stop)


def part1(aoc_input: AocInputT) -> int:
    seed, start, stop = aoc_input
    length = start + stop
    i = 0

    while len(seed) < length:
        seed += seed[i : i + i + 1][::-1]
        i += 1

    return seed[start - 1 : length - 1]


def part2(aoc_input: AocInputT) -> int:
    k = lambda n: ((8 * n + 1) ** 0.5 - 1) // 2
    A = lambda n: 2 * k(n) - n + (k(n) * (k + 1)) // 2


def main() -> None:
    with open("../inputs/day_08.txt") as file:
        aoc_raw_input = file.read().strip()
    aoc_input = parse_input(aoc_raw_input if is_final else TEST_INPUT)

    print(part1(aoc_input))
    print(part2(aoc_input))


if __name__ == "__main__":
    main()
