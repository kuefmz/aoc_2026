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
    day_folder = Path(__file__).resolve().parent
    for part, solve in enumerate((part1, part2), start=1):
        for filename in ("input1.txt", "input2.txt"):
            answer = solve(day_folder / filename)
            print(f"{filename} (Part {part}): {answer}")
