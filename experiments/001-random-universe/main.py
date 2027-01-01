#!/usr/bin/env python3
"""Generate a small fictional universe from controlled randomness."""

from __future__ import annotations

import argparse
import json
import random
import sys
from dataclasses import dataclass


COLORS = {
    "cyan": "\033[96m",
    "magenta": "\033[95m",
    "yellow": "\033[93m",
    "green": "\033[92m",
    "blue": "\033[94m",
    "dim": "\033[2m",
    "reset": "\033[0m",
}


def paint(text: str, color: str, enabled: bool = True) -> str:
    """Apply a terminal color when output is attached to a color-capable TTY."""
    if not enabled:
        return text
    return f"{COLORS[color]}{text}{COLORS['reset']}"


@dataclass(frozen=True)
class Universe:
    name: str
    age_years: int
    galaxies: int
    planets: int
    civilizations: int
    black_holes: int
    civilization_details: tuple[tuple[str, str], ...]
    events: tuple[str, ...]


def random_name(rng: random.Random) -> str:
    prefixes = ["Astra", "Vel", "Nyx", "Orion", "Kairo", "Luma", "Zyra"]
    cores = ["nex", "ora", "eon", "aris", "yra", "ion", "eth"]
    suffixes = [" Prime", " Reach", " Expanse", " Drift", " Spiral", ""]
    return f"{rng.choice(prefixes)}{rng.choice(cores)}{rng.choice(suffixes)}"


def generate_universe(rng: random.Random) -> Universe:
    galaxies = rng.randint(2_000, 80_000)
    planets = galaxies * rng.randint(80_000, 900_000)
    civilization_names = ["Mira", "Thren", "Oxo", "Vey", "Keth", "Sola", "Ruun"]
    civilization_suffixes = ["Collective", "Conclave", "Dynasty", "Syndicate", "Choir"]
    technologies = ["stone-age clever", "quantum-literate", "star-forging", "dimension-folding"]
    details = tuple(
        (
            f"{rng.choice(civilization_names)} {rng.choice(civilization_suffixes)}",
            rng.choice(technologies),
        )
        for _ in range(rng.randint(2, 4))
    )
    events = tuple(
        rng.sample(
            [
                "A moon developed a suspiciously good sense of humor.",
                "Two wormholes briefly exchanged postcards.",
                "Every comet in one sector started glowing lavender.",
                "A black hole sneezed and misplaced a constellation.",
                "The laws of physics took a long weekend.",
            ],
            k=2,
        )
    )
    return Universe(
        name=random_name(rng),
        age_years=rng.randint(4, 14) * 10**9 + rng.randint(0, 999_999_999),
        galaxies=galaxies,
        planets=planets,
        civilizations=rng.randint(3, 900_000),
        black_holes=rng.randint(12, 90_000),
        civilization_details=details,
        events=events,
    )


def render(universe: Universe, colors: bool, seed: int | None = None) -> str:
    line = paint("═" * 58, "cyan", colors)
    title = paint("✦  CHAOS-LAB :: RANDOM UNIVERSE  ✦", "magenta", colors)
    rows = [
        ("Universe", universe.name, "yellow"),
        ("Age", f"{universe.age_years:,} years", "green"),
        ("Galaxies", f"{universe.galaxies:,}", "blue"),
        ("Planets", f"{universe.planets:,}", "blue"),
        ("Civilizations", f"{universe.civilizations:,}", "green"),
        ("Black holes", f"{universe.black_holes:,}", "magenta"),
    ]
    output = [line, f"  {title}", line, ""]
    output.extend(f"  {label:<16} {paint(value, color, colors)}" for label, value, color in rows)
    output.extend(["", paint("  Known civilizations", "cyan", colors)])
    output.extend(
        f"    • {name:<25} {paint(technology, 'yellow', colors)}"
        for name, technology in universe.civilization_details
    )
    output.extend(["", paint("  Unexpected events", "cyan", colors)])
    output.extend(f"    • {event}" for event in universe.events)
    if seed is not None:
        output.extend(["", paint(f"  Seed: {seed}", "dim", colors)])
    output.extend(["", paint("  The dice have been cast. Reality is now somebody's problem.", "dim", colors), line])
    return "\n".join(output)


def serialize(universe: Universe, seed: int | None = None) -> dict[str, object]:
    """Return a JSON-friendly representation for scripts and future experiments."""
    return {
        "name": universe.name,
        "age_years": universe.age_years,
        "galaxies": universe.galaxies,
        "planets": universe.planets,
        "civilizations": universe.civilizations,
        "black_holes": universe.black_holes,
        "civilization_details": [
            {"name": name, "technology": technology}
            for name, technology in universe.civilization_details
        ],
        "events": list(universe.events),
        **({"seed": seed} if seed is not None else {}),
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate a fictional random universe.")
    parser.add_argument("--seed", type=int, help="Use a fixed seed for a repeatable universe.")
    parser.add_argument("--count", type=int, default=1, help="Generate this many universes (default: 1).")
    parser.add_argument("--no-color", action="store_true", help="Disable ANSI terminal colors.")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report.")
    args = parser.parse_args()
    if args.count < 1:
        parser.error("--count must be at least 1")
    return args


def main() -> int:
    args = parse_args()
    colors = sys.stdout.isatty() and not args.no_color
    rng = random.Random(args.seed)
    universes = [generate_universe(rng) for _ in range(args.count)]
    if args.json:
        payload = [serialize(universe, args.seed if args.count == 1 else None) for universe in universes]
        print(json.dumps(payload[0] if args.count == 1 else payload, indent=2))
        return 0
    for index, universe in enumerate(universes):
        if index:
            print()
        seed = args.seed if args.seed is not None and args.count == 1 else None
        print(render(universe, colors, seed=seed))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
