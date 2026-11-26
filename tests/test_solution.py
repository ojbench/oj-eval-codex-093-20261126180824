"""Run the statement samples and small movement/scoring regressions."""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
EXECUTABLE = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "code"


def check(data, expected):
    result = subprocess.run(
        [str(EXECUTABLE)], input=data, text=True, capture_output=True,
        check=True, timeout=2,
    )
    assert result.stdout.strip() == expected, (data, expected, result.stdout)


samples = re.findall(r"```\n(.*?)\n```", (ROOT / "README.md").read_text(), re.S)
for index in (0, 2):
    check(samples[index], samples[index + 1])


def board(cells, expected):
    grid = [[0] * 10 for _ in range(10)]
    for row, col, value in cells:
        grid[row][col] = value
    check("\n".join(" ".join(map(str, row)) for row in grid), expected)


board([(0, 0, 4)], "Silly Pacman")
board([(0, 0, 4), (0, 1, 3)], "-500")
board([(0, 0, 4), (1, 0, 2), (2, 0, 3)], "-498")
board([(0, 0, 4), (0, 1, 2)], "Silly Pacman")
# A right-hand dead end is revisited before reaching the ghost to the north.
board([(4, 4, 4), (4, 5, 2), (3, 4, 3)], "-498")
# Prefer the right-hand bean and ghost over the ghost straight ahead.
board([(4, 4, 4), (3, 4, 3), (4, 5, 2), (4, 6, 3)], "-498")
print("Passed 2 statement samples and 6 edge cases.")
