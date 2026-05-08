fighters = ["Mario", "Link", "Pikachu"]

it = iter(fighters)

print("first pass on iterator:", list(it))
print("second pass on SAME iterator:", list(it))
print()
print("iter(it) is it ->", iter(it) is it)
print("(calling iter() on an iterator returns itself, NOT a reset)")
print()
print("to start over, get a fresh iterator from the iterable:")
print("list(iter(fighters)):", list(iter(fighters)))
