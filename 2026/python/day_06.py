import math
import re
from collections import defaultdict
from collections.abc import Mapping

import numpy as np

type AocInputT = Mapping[int, list[int]]


TEST_INPUT = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

is_final = True


def parse_input(aoc_raw_input: str) -> AocInputT:
    graph = defaultdict(list)

    for entry in aoc_raw_input.split():
        src, *dsts = map(int, re.split(r"[,-]", entry))

        graph[src].extend(dsts)
        for dst in dsts:
            graph[dst].append(src)

    return graph


def find_grid(graph: AocInputT) -> tuple[int, dict[int, complex]]:
    depth = {}
    coords = {}
    seen = set()

    i = 0
    directions = (1j, 1, -1j, -1)

    stack = [(next(v for v, e in graph.items() if len(e) == 2), 0)]
    while stack:
        tag, coord = stack.pop()

        seen.add(tag)
        coords[tag] = coord
        depth.setdefault(tag, i // 4)

        proposed = coord + directions[i % 4]

        def clashes(u: int) -> int:
            return sum(abs(coords[v] - proposed) != 1 for v in graph[u] if v in coords)

        neighbors = sorted(
            (u for u in graph[tag] if u not in seen),
            key=lambda u: (clashes(u), len(graph[u]), depth.get(u, math.inf)),
        )

        # only happens in middle node
        if not neighbors:
            continue

        x, *y = neighbors
        if not y:  # turn
            i += 1
            proposed = coord + directions[i % 4]
        else:
            depth[x], depth[y[0]] = i // 4, i // 4 + 1
        stack.append((x, proposed))

    return tag, coords


def transform(
    coords: dict[int, complex], triplet: dict[int, complex], z: complex
) -> complex:
    target_coords = np.array(list(triplet.values()))
    original_coords = np.array([coords[k] for k in triplet])

    m = np.column_stack([original_coords, original_coords.conjugate(), np.ones(3)])
    a, b, c = np.linalg.solve(m, target_coords)

    return z * a + z.conjugate() * b + c


def part1(aoc_input: AocInputT) -> int:
    middle, _ = find_grid(aoc_input)
    return middle


def part2(aoc_input: AocInputT) -> str:
    _, coords = find_grid(aoc_input)

    if is_final:
        z = transform(coords, {1: 47 + 30j, 2: 29 + 59j, 3: 56 + 35j}, coords[2026])
    else:
        z = transform(coords, {1: 11 + 20j, 2: 10 + 22j, 3: 12 + 20j}, coords[7])
    return f"{round(z.real)},{round(z.imag)}"


def main() -> None:
    with open("../inputs/day_06.txt") as file:
        aoc_raw_input = file.read().strip()
    aoc_input = parse_input(aoc_raw_input if is_final else TEST_INPUT)

    print(part1(aoc_input))
    print(part2(aoc_input))


if __name__ == "__main__":
    main()
