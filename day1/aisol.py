from collections import Counter
from math import prod
from pathlib import Path


def solve(path: Path) -> tuple[int, int]:
    counts = Counter(map(int, path.read_text(encoding="utf-8").split()))
    ranked = counts.most_common()
    part1 = prod(container_id for container_id, _ in ranked[:3])
    part2 = prod(container_id for container_id, _ in ranked[-3:])
    return part1, part2


if __name__ == "__main__":
    day_folder = Path(__file__).resolve().parent
    for filename in ("input1.txt", "input2.txt"):
        part1, part2 = solve(day_folder / filename)
        print(f"{filename} (Part 1): {part1}")
        print(f"{filename} (Part 2): {part2}")
