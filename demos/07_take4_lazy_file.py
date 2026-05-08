from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "fighters.txt"


class SmashRoster:
    def __init__(self, path):
        self.path = path

    def __iter__(self):
        with open(self.path) as f:
            for line in f:
                fighter = line.strip()
                if fighter:
                    print(f"  [reading from disk] {fighter}")
                    yield fighter


roster = SmashRoster(DATA)

print("note: SmashRoster only stores the path, no data in memory yet")
print()

for fighter in roster:
    print("selected:", fighter)
    if fighter == "Pikachu":
        break

print()
print("loop broke at Pikachu -> the rest of the file was never read.")
