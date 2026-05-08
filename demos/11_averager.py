"""Slide 19 - Classic coroutine: a stateful running average driven by .send()."""


def averager():
    total = 0.0
    count = 0
    average = 0.0
    while True:
        value = yield average
        total += value
        count += 1
        average = total / count


avg = averager()

print("prime with next(avg) ->", next(avg))
print("avg.send(10) ->", avg.send(10))
print("avg.send(30) ->", avg.send(30))
print("avg.send(5)  ->", avg.send(5))
print("avg.send(20) ->", avg.send(20))

avg.close()

try:
    avg.send(99)
except StopIteration:
    print("avg.send(99) after close -> StopIteration (coroutine is closed)")
