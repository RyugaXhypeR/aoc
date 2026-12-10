from dataclasses import dataclass, field

type AocInputT = LocInst

TEST_INPUT = """\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

is_final = True

type Coord = tuple[int, int]


@dataclass
class LocInst:
    known: dict[str, Coord] = field(default_factory=dict)
    relative: dict[str, tuple[Coord, str]] = field(default_factory=dict)
    between: dict[str, tuple[str, str]] = field(default_factory=dict)


def parse_input(aoc_raw_input: str) -> AocInputT:
    loc_inst = LocInst()

    for entry in aoc_raw_input.splitlines():
        match entry.split():
            case [tag, "is", "at", coords]:
                loc_inst.known[tag] = tuple(map(int, coords.split(",")))
            case [tag, "is", coords, "from", ref]:
                loc_inst.relative[tag] = (tuple(map(int, coords.split(","))), ref)
            case [tag, "is", "between", ref1, "and", ref2]:
                loc_inst.between[tag] = (ref1, ref2)

    return loc_inst


def part1(aoc_input: AocInputT) -> int:
    while "SHOVEL" not in aoc_input.known:
        for tag, ((dx, dy), ref) in aoc_input.relative.items():
            if ref in aoc_input.known:
                x, y = aoc_input.known[ref]
                aoc_input.known[tag] = (x + dx, y + dy)

        for tag, (ref1, ref2) in aoc_input.between.items():
            if ref1 in aoc_input.known and ref2 in aoc_input.known:
                x, y = aoc_input.known[ref1]
                p, q = aoc_input.known[ref2]
                aoc_input.known[tag] = (x + p >> 1, y + q >> 1)

    return ",".join(map(str, aoc_input.known["SHOVEL"]))


def part2(aoc_input: AocInputT) -> int:
    for tag in (q := ["X"]):
        if tag in aoc_input.known:
            print("terminal", tag)
            continue
        elif tag in aoc_input.relative:
            print("relative", tag, aoc_input.relative[tag][1])
            q.append(aoc_input.relative[tag][1])
        elif tag in aoc_input.between:
            print("between", tag, aoc_input.between[tag])
            q.extend(aoc_input.between[tag])
        else:
            print("unkown", tag)

    return ",".join(map(str, aoc_input.known["X"]))


def main() -> None:
    with open("../inputs/day_07.txt") as file:
        aoc_raw_input = file.read().strip()
    aoc_input = parse_input(aoc_raw_input if is_final else TEST_INPUT)

    print(part1(aoc_input))
    print(part2(aoc_input))


if __name__ == "__main__":
    main()
