import argparse
from collections import Counter
from heapq import nsmallest
from math import prod
from pathlib import Path


def count_ids(path: Path) -> Counter[int]:
    with path.open(encoding="utf-8") as file:
        return Counter(int(line) for line in file if line.strip())


def part1(path: Path) -> int:
    counts = count_ids(path)
    return prod(container_id for container_id, _ in counts.most_common(3))


def part2(path: Path) -> int:
    counts = count_ids(path)
    return prod(nsmallest(3, counts, key=counts.__getitem__))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run one part of Day 1.")
    parser.add_argument("part", type=int, choices=(1, 2))
    args = parser.parse_args()
    solve = (part1, part2)[args.part - 1]

    day_folder = Path(__file__).resolve().parent
    for filename in ("input1.txt", "input2.txt"):
        answer = solve(day_folder / filename)
        print(f"{filename} (Part {args.part}): {answer}")
