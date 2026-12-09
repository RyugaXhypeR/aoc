type AocInputT = list[str]

TEST_INPUT = "[9] [*9] [/2] [1->9] [oct] [bksp]"

is_final = True


def parse_input(aoc_raw_input: str) -> AocInputT:
    return aoc_raw_input.split()


def operate(result: int, instruction: str) -> int:
    match list(instruction[1:-1]):
        case ["o", "c", "t"]:
            return int(oct(result)[2:])
        case ["b", "k", "s", "p"]:
            return result // 10
        case ["*", n]:
            return result * int(n)
        case ["/", n]:
            return result // int(n)
        case [m, "-", ">", n]:
            return int(str(result).replace(m, n))
        case [n]:
            return result * 10 + int(n)
        case n:
            raise NotImplementedError


def possible_answers(
    all_instructions: list[str], *, max_depth: int | None = None
) -> set[int]:
    found = {0}

    for prev_result, depth in (q := [(0, 0)]):
        for instruction in all_instructions:
            result = operate(prev_result, instruction)
            if result in found or result > 9999:
                continue

            if max_depth is not None and depth == max_depth:
                continue

            found.add(result)
            q.append((result, depth + 1))

    return found


def part1(aoc_input: AocInputT) -> int:
    return sum(possible_answers(aoc_input, max_depth=3))


def part2(aoc_input: AocInputT) -> int:
    return sum(possible_answers(aoc_input))


def main() -> None:
    with open("../inputs/day_05.txt") as file:
        aoc_raw_input = file.read().strip()
    aoc_input = parse_input(aoc_raw_input if is_final else TEST_INPUT)

    print(part1(aoc_input))
    print(part2(aoc_input))


if __name__ == "__main__":
    main()
