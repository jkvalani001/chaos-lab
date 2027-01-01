# 001 — Random Universe

This first chaos-lab experiment rolls a fresh fictional universe from a few
controlled random ranges. It is intentionally small, readable, and easy to
extend with stranger cosmic details.

## Run it

From the repository root:

```bash
python3 experiments/001-random-universe/main.py
```

Use `--seed` when you want to revisit the same universe, or `--no-color` when
the output is being redirected to a file:

```bash
python3 experiments/001-random-universe/main.py --seed 42 --no-color
```

Generate a small batch when you want to compare several realities:

```bash
python3 experiments/001-random-universe/main.py --count 3
```

For scripts, request JSON instead of the colorful report:

```bash
python3 experiments/001-random-universe/main.py --seed 42 --json
```

With `--count`, JSON contains an array of universe objects; without it, the
single universe object is printed directly.

Each run reports a universe name, age, galaxy and planet counts, civilization
count, black holes, named civilizations with technology levels, and two
unexpected cosmic events.

## Test it

The experiment uses Python's built-in `unittest` runner:

```bash
python3 -m unittest discover -s experiments/001-random-universe -p 'test_*.py'
```

The tests check seeded repeatability, sensible generated ranges, and the main
sections of the rendered report.

## Dependencies

The MVP uses only Python's standard library. `requirements.txt` is kept as a
placeholder for future iterations that may add creative coding libraries.
