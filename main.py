#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe — a scent-pyramid ratio solver.

Fresh architecture: a ratio solver over a scent pyramid. Each phase
holds materials with parts; the solver converts parts to drops,
checks the pyramid balance (top light, heart full, base deep), and
renders the mix, maceration and dilution steps. A gate enforces the
1000-character cap. Pure stdlib, no network, no clock, no randomness.
"""

import os
import sys

# phase -> [(material, parts, job)]
PYRAMID = {
    "top": [("saffron", 2, "leathery spice spark")],
    "heart": [("jasmine", 8, "white floral glow"),
              ("cedarwood", 6, "dry woody spine")],
    "base": [("amberwood", 10, "warm mineral amber"),
             ("fir resin", 4, "sweet balsamic depth")],
}

MACERATION_DAYS = 42
TARGET_PCT = 20  # extrait strength
CONCENTRATE_ML = 20.0
ALCOHOL_ML = 80.0

SAFETY = [
    "Patch test on your inner arm, wait 24 hours; saffron and jasmine can irritate sensitive skin.",
    "Alcohol is flammable: no flame, mix with the window open.",
    "Store in dark glass, cool and dark, labelled, away from children.",
]


def drops(pyramid):
    """1 part = 2 drops; returns (rows, total drops, total ml)."""
    rows = []
    for phase in ("top", "heart", "base"):
        for name, parts, job in pyramid[phase]:
            rows.append((phase, name, parts * 2, job))
    total = sum(d for *_, d, _ in rows)
    return rows, total, round(total * 0.05, 2)


def render(pyramid):
    rows, total_drops, total_ml = drops(pyramid)
    lines = ["BACCARAT ROUGE 540 AT HOME - DIY INSPIRED-BY RECIPE (not the commercial formula)"]
    lines.append("")
    for phase in ("top", "heart", "base"):
        members = [r for r in rows if r[0] == phase]
        parts = ", ".join(f"{name} {d} drops ({job})" for _, name, d, job in members)
        lines.append(f"{phase.upper()}: {parts}.")
    lines.append("")
    lines.append(
        f"MIX: base first, then heart, then top, in dark glass; swirl gently. "
        f"Concentrate: {total_ml} ml from {total_drops} drops."
    )
    lines.append(f"MACERATE: cap and rest {MACERATION_DAYS} days in the dark, swirling once a week.")
    lines.append(
        f"DILUTE: {CONCENTRATE_ML:g} ml concentrate with {ALCOHOL_ML:g} ml perfumer's "
        f"alcohol for a {TARGET_PCT}% extrait; rest 7 more days, then filter if cloudy."
    )
    lines.append("")
    lines.append("SAFETY: " + " ".join(SAFETY))
    return "\n".join(lines) + "\n"


def gate(text):
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"gate: recipe is {len(text)} chars, must be 1-1000")
    for word in ("saffron", "jasmine", "amberwood", "Patch test", "flammable"):
        if word not in text:
            raise SystemExit(f"gate: recipe must mention {word}")
    # Pyramid balance: the top stays light, the heart and base carry weight.
    rows, _, _ = drops(PYRAMID)
    top = sum(d for p, _, d, _ in rows if p == "top")
    heart = sum(d for p, _, d, _ in rows if p == "heart")
    if not top < heart:
        raise SystemExit("gate: pyramid is unbalanced: top must be lighter than heart")


def main(argv):
    text = render(PYRAMID)
    gate(text)
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return text


if __name__ == "__main__":
    main(sys.argv)
