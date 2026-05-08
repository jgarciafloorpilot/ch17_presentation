import re
import reprlib

RE_WORD = re.compile(r"\w+")


class Sentence:
    def __init__(self, text):
        self.text = text
        self.words = RE_WORD.findall(text)

    def __getitem__(self, index):
        return self.words[index]

    def __len__(self):
        return len(self.words)

    def __repr__(self):
        return f"Sentence({reprlib.repr(self.text)})"


s = Sentence('"The time has come," the Walrus said,')

print("repr:", s)
print("len:", len(s))
print("s[0]:", s[0])
print("s[5]:", s[5])
print("s[-1]:", s[-1])

print()
print("for word in s  (no __iter__ defined!):")
for word in s:
    print(" -", word)
