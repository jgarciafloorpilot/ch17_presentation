fighters = ["Mario", "Link", "Pikachu"]

it = iter(fighters)

print("next(it):", next(it))
print("next(it):", next(it))
print("next(it):", next(it))

try:
    next(it)
except StopIteration:
    print("next(it): StopIteration -> done")

print()
print("for loop does the same three things automatically:")
for fighter in fighters:
    print(" -", fighter)
