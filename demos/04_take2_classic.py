class SmashRoster:
    def __init__(self, fighters):
        self.fighters = fighters

    def __iter__(self):
        return SmashRosterIterator(self.fighters)


class SmashRosterIterator:
    def __init__(self, fighters):
        self.fighters = fighters
        self.index = 0

    def __next__(self):
        try:
            fighter = self.fighters[self.index]
        except IndexError:
            raise StopIteration
        self.index += 1
        return fighter

    def __iter__(self):
        return self


roster = SmashRoster(["Mario", "Link", "Pikachu"])

print("first pass:")
for f in roster:
    print(" -", f)

print("second pass (fresh iterator each time):")
for f in roster:
    print(" -", f)
