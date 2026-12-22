"""Golden Hour: an original kitchen perfume recipe.

Design: one 10 g spray bottle at 10% scent strength. The scent
concentrate is 1.00 g, split 25% bright fruity top, 50% floral
heart, and 25% soft base, so the flowers lead while the fruit
sparkles first and musk-vanilla stays on skin longest.
"""

import os

TOP = [
    ("pear", 0.06),
    ("melon", 0.04),
    ("magnolia", 0.04),
    ("peach", 0.05),
    ("mandarin", 0.03),
    ("bergamot", 0.03),
]
HEART = [
    ("jasmine", 0.12),
    ("lily-of-the-valley", 0.07),
    ("tuberose", 0.06),
    ("freesia", 0.05),
    ("rose", 0.07),
    ("orchid", 0.04),
    ("plum", 0.05),
    ("violet", 0.04),
]
BASE = [
    ("musk", 0.10),
    ("vanilla", 0.07),
    ("cedar", 0.04),
    ("blackberry", 0.04),
]


def line(label, notes):
    parts = ", ".join(f"{name} {grams:.2f} g" for name, grams in notes)
    return f"{label}: {parts}."


def recipe():
    total = sum(g for _, g in TOP + HEART + BASE)
    assert abs(total - 1.00) < 1e-9, total
    lines = [
        "Golden Hour, inspired by J'adore's public notes (an original "
        "blend, not its formula): one 10 g spray bottle.",
        "Skin-safe fragrance oils/accords in 9.00 g perfumer's alcohol "
        "+ 1.00 g scent (25% top, 50% heart, 25% base).",
        line("Top", TOP),
        line("Heart", HEART),
        line("Base", BASE),
        "Mix: Stir the base into the alcohol in a clean glass bottle, "
        "then add the heart and swirl until clear. Add the top last, "
        "cap, and shake gently for 30 seconds.",
        "Macerate 14 days in a cool dark cupboard, shaking daily, "
        "then rest 2 days before wearing.",
        "Patch-test a drop inside your elbow for 24 hours; skip it "
        "if skin itches/reddens, and obey supplier skin-safe limits.",
    ]
    return "\n".join(lines) + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = recipe()
    assert 1 <= len(text) <= 900, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
