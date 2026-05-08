"""Slide 16 - yield from: delegate, especially good for recursive generators."""


def tree(cls, level=0):
    yield cls.__name__, level
    for sub in cls.__subclasses__():
        yield from tree(sub, level + 1)


def display(cls):
    for name, level in tree(cls):
        print("    " * level + f"{level=} {name=}")


print("ArithmeticError hierarchy:")
display(ArithmeticError)

print()
print("flat case (yield from a list literal):")


def roster():
    yield "Mario"
    yield from ["Link", "Pikachu", "Samus"]
    yield "Kirby"


print(list(roster()))
