from pathlib import Path


def part1(grid: list[str]) -> int:
    rows = [int(row.replace(".", "0").replace("#", "1"), 2) for row in grid]
    limit = min(len(rows), len(grid[0]))
    squares = 0
    for side in range(1, limit):
        for top in range(len(rows) - side):
            shared = rows[top] & rows[top + side]
            squares += (shared & (shared >> side)).bit_count()
    return squares


def part2(grid: list[str]) -> int:
    trees_by_row = [
        [x for x, tile in enumerate(row) if tile == "#"] for row in grid
    ]
    trees = {(x, y) for y, row in enumerate(trees_by_row) for x in row}
    squares = 0

    # Start at the top corner (top-left for a grid-aligned square).
    # The rightward side (dx, dy) rotates to the leftward side (-dy, dx).
    for y, row in enumerate(trees_by_row):
        for x in row:
            for dy in range(len(grid) - y):
                for right_x in trees_by_row[y + dy]:
                    dx = right_x - x
                    if dx > 0 and (x - dy, y + dx) in trees:
                        squares += (right_x - dy, y + dy + dx) in trees
    return squares


if __name__ == "__main__":
    day_folder = Path(__file__).resolve().parent
    for part, solve in enumerate((part1, part2), start=1):
        for filename in ("input1.txt", "input2.txt"):
            grid = (day_folder / filename).read_text(encoding="utf-8").splitlines()
            print(f"{filename} (Part {part}): {solve(grid)}")
