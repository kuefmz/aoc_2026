from collections import Counter
from pathlib import Path

COLORS = "roygbv"


def part1(program: str) -> int:
    distance = 0
    current = 0
    for color in program:
        target = COLORS.index(color)
        distance += (target - current) % len(COLORS) or len(COLORS)
        current = target
    return distance


def part2(program: str) -> int:
    counts = Counter(program)
    distance = 0
    current = 0

    # The longest move uses the current color, then checks backward
    # through the cycle. Use every instruction of a color before moving on.
    for offset in range(len(COLORS)):
        target = -offset % len(COLORS)
        count = counts[COLORS[target]]
        if count:
            distance += (target - current) % len(COLORS) or len(COLORS)
            distance += (count - 1) * len(COLORS)
            current = target
    return distance


if __name__ == "__main__":
    day_folder = Path(__file__).resolve().parent
    for part, solve in enumerate((part1, part2), start=1):
        for filename in ("input1.txt", "input2.txt"):
            program = (day_folder / filename).read_text(encoding="utf-8").strip()
            print(f"{filename} (Part {part}): {solve(program)}")
