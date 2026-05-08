# Fluent Python Ch.17 — Presentation Demos

Companion repo for a ~20-minute presentation on **Iterators, Generators, and Classic Coroutines** (_Fluent Python, 2e_ — Chapter 17).

- Demos: [`demos/`](./demos)
- Shared dataset: [`data/fighters.txt`](./data/fighters.txt) — Smash Bros roster, used by takes 4, 5, and the `itertools` pipeline

Stdlib only. Python 3.13. No third-party dependencies.

---

## Run a demo

```bash
uv run python demos/01_protocol.py
```

That's it — every demo follows the same pattern. From the repo root:

```bash
uv run python demos/<file>.py
```

---

## Demo cheat sheet

| #   | Slide | File                    | What it shows                                                                |
| --- | ----- | ----------------------- | ---------------------------------------------------------------------------- |
| 01  | 3     | `01_protocol.py`        | Manual `iter` / `next` / `StopIteration`. The whole protocol in 6 lines.     |
| 02  | 4     | `02_take1_sentence.py`  | **Take #1** — `Sentence` iterable via `__getitem__` fallback. No `__iter__`. |
| 03  | 6     | `03_exhaustion.py`      | Iterators are one-way; `iter(it) is it`; how to restart.                     |
| 04  | 8     | `04_take2_classic.py`   | **Take #2** — Classic Iterator pattern with separate iterator class.         |
| 05  | 10    | `05_take3_generator.py` | **Take #3** — `__iter__` as a generator function. Half the code.             |
| 06  | 11    | `06_gen_trace.py`       | `yield` actually suspends — interleaved `start / continue / end` output.     |
| 07  | 12    | `07_take4_lazy_file.py` | **Take #4** — Lazy file-backed roster. Break early → unread tail.            |
| 08  | 13    | `08_take5_genexp.py`    | **Take #5** — Generator expression version. List comp vs genexp.             |
| 09  | 15    | `09_pipeline.py`        | `itertools.islice / pairwise / chain` + a lazy filter→map pipeline.          |
| 10  | 16    | `10_yield_from.py`      | `yield from` walking the `ArithmeticError` subclass tree.                    |
| 11  | 19    | `11_averager.py`        | Classic coroutine — running average driven by `.send()`.                     |

Each file is a single short script with `print` output that lines up with what the slide claims it'll show.
