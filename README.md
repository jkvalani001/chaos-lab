# chaos-lab

`chaos-lab` is a personal playground for random experiments, unusual ideas,
simulations, and creative coding. Each experiment is deliberately small enough
to understand and playful enough to invite another run.

The project is built with vibe coding: quick, curious iterations where human
direction and AI-assisted coding work together. AI can help sketch ideas,
explore implementations, and polish documentation; each change is still
reviewed, run, and committed as a meaningful piece of the project.

## Experiments

- `001-random-universe` — generate a fictional universe from controlled chaos.

## Running an experiment

From the repository root:

```bash
python3 experiments/001-random-universe/main.py
```

To run the experiment's checks:

```bash
python3 -m unittest discover -s experiments/001-random-universe -p 'test_*.py'
```

For a repeatable batch of three universes:

```bash
python3 experiments/001-random-universe/main.py --seed 2027 --count 3
```

The generator can also emit JSON for use by scripts:

```bash
python3 experiments/001-random-universe/main.py --seed 2027 --json
```

Each experiment keeps its own README and dependency notes so future projects
can use the language and tools that suit them best.

## Future ideas

Possible next experiments include a procedural alien language, a tiny weather
simulation, a generative dungeon map, and a machine that invents impossible
instruments.
