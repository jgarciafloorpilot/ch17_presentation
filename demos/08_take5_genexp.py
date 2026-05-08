"""Slide 13 - Take #5: Generator expression instead of a generator function."""

from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "fighters.txt"


class SmashRoster:
    def __init__(self, path):
        self.path = path

    def __iter__(self):
        with open(self.path) as f:
            yield from (
                line.strip()
                for line in f
                if line.strip()
            )


roster = SmashRoster(DATA)

print("eager list comprehension vs lazy generator expression:")
eager = [c * 3 for c in "AB"]
lazy = (c * 3 for c in "AB")
print("  list comp ->", eager)
print("  genexp    ->", lazy)
print("  list(genexp) ->", list(lazy))

print()
print("roster iteration via genexp:")
for fighter in roster:
    print(" -", fighter)
    if fighter == "Pikachu":
        break
