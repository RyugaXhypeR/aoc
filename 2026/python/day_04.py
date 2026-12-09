type AocInputT = list[str]

TEST_INPUT = """\
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""

is_final = True


def parse_input(aoc_raw_input: str) -> AocInputT:
    return aoc_raw_input.splitlines()


def match_barcode(barcode: str, instruction_len: int) -> bool:
    prefix = list(barcode[:instruction_len])

    for i, code in enumerate(barcode):
        j = i % instruction_len

        if code == "?":
            continue

        if prefix[j] == "?":
            prefix[j] = code
        elif prefix[j] != code:
            return False

    return True


def part1(aoc_input: AocInputT) -> int:
    return sum(
        next(k for k in range(1, len(barcode) + 1) if match_barcode(barcode, k))
        for barcode in aoc_input
    )


def part2(aoc_input: AocInputT) -> int:
    barcode = "".join(aoc_input)
    return next(k for k in range(1, len(barcode) + 1) if match_barcode(barcode, k))


def main() -> None:
    with open("../inputs/day_04.txt") as file:
        aoc_raw_input = file.read().strip()
    aoc_input = parse_input(aoc_raw_input if is_final else TEST_INPUT)

    print(part1(aoc_input))
    print(part2(aoc_input))


if __name__ == "__main__":
    main()
