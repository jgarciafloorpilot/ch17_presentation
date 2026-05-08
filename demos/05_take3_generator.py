class SmashRoster:
    def __init__(self, fighters):
        self.fighters = fighters

    def __iter__(self):
        for fighter in self.fighters:
            yield fighter


roster = SmashRoster(["Mario", "Link", "Pikachu"])

print("first pass: ", list(roster))
print("second pass:", list(roster))

print()
print("each iter(roster) is a fresh, independent generator object:")
g1 = iter(roster)
g2 = iter(roster)
print(" g1:", g1)
print(" g2:", g2)
print(" g1 is g2:", g1 is g2)
