"""Solve both parts of Advent of Code 2026 Day 1."""

import argparse
from collections import Counter
from math import prod
from pathlib import Path


def solve(puzzle_input: str) -> tuple[int, int]:
    counts = Counter(map(int, puzzle_input.split()))
    if len(counts) < 6:
        raise ValueError("Expected at least six distinct container IDs.")

    ids_by_frequency = sorted(counts, key=counts.__getitem__)
    return prod(ids_by_frequency[-3:]), prod(ids_by_frequency[:3])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "input_file", nargs="?", type=Path,
        default=Path(__file__).with_name("input2.txt"),
    )
    args = parser.parse_args()
    try:
        part1, part2 = solve(args.input_file.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        parser.error(f"{args.input_file}: {error}")

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")


if __name__ == "__main__":
    main()
