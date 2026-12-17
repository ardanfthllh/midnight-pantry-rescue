"""Midnight Pantry Rescue Recipe Cards - a make.fun bounty entry.

One recipe card for a real late-night dish built only from pantry
and freezer staples: peanut-chilli noodles with frozen peas.

Gate from the kit: /output/entry.txt is UTF-8 text of 1 to 1000
characters. The brief adds: one card of 600 to 950 characters,
several lines, with ingredients, exact ratios, a step-by-step
method and one pro tip.

Why this dish wins at midnight:
- Every ingredient keeps for months (dry noodles, peanut butter,
  soy, vinegar, chilli) or sits in the freezer (peas), so the card
  works when the shops are shut and the fridge is bare.
- The sauce ratio is stated as numbers a tired cook can scale:
  peanut butter : soy sauce : vinegar = 6 : 3 : 2 by weight/volume
  (30 g : 15 ml : 10 ml for one bowl).
- One pot plus the eating bowl: the sauce is whisked in the bowl,
  the noodles land on it, and there is almost nothing to wash.
- The pro tip is the one real failure mode of peanut sauce: it
  seizes and looks split before the hot starchy noodle water
  emulsifies it, and cold water makes it worse, not better.

Deterministic, standard library only, no network, no input files.
The output folder comes from OUTPUT_DIR (or MAKEFUN_OUTPUT_DIR),
defaulting to /output; it is created if missing and never deleted,
because the grader mounts it.
"""

import os

TITLE = "MIDNIGHT PEANUT-CHILLI NOODLES (1 bowl, 10 min)"

# (amount, ingredient) - every quantity exact, grams and millilitres.
NEED = [
    ("100g", "spaghetti or instant noodles"),
    ("80g", "frozen peas"),
    ("30g", "peanut butter"),
    ("15ml", "soy sauce"),
    ("10ml", "rice vinegar"),
    ("5g", "sugar"),
    ("5ml", "sesame oil"),
    ("2g", "chilli flakes"),
    ("5g", "grated garlic (1 clove)"),
    ("5g", "salt"),
]

RATIO = "Sauce ratio: peanut butter:soy:vinegar = 6:3:2."

STEPS = [
    "Boil noodles in 1L water + salt, 1 min less than the packet "
    "says; peas in for the last 2 min.",
    "Meanwhile whisk peanut butter, soy, vinegar, sugar, oil, "
    "chilli and garlic in your eating bowl to a thick paste.",
    "Save 80ml cooking water; drain; tip noodles and peas onto "
    "the paste with 45ml of the hot water.",
    "Toss hard 30 sec until glossy and clinging; loosen with "
    "extra water 15ml at a time if tight. Eat from the bowl.",
]

SWAPS = (
    "Swaps: no peas, 80g drained canned corn; no peanut butter, "
    "30g tahini + 5g extra sugar."
)

PRO_TIP = (
    "Pro tip: clumpy for the first 10 sec is normal - keep "
    "tossing; hot starchy water emulsifies it. Cold water turns "
    "peanut butter to glue."
)


def render():
    need = "; ".join(f"{amount} {item}" for amount, item in NEED)
    lines = [TITLE, f"Need: {need}.", RATIO]
    for number, step in enumerate(STEPS, start=1):
        lines.append(f"{number}) {step}")
    lines.append(SWAPS)
    lines.append(PRO_TIP)
    return "\n".join(lines)


def validate(text):
    # Brief target 600-950 characters; gate cap is 1000.
    assert 600 <= len(text) <= 950, f"{len(text)} chars, brief is 600-950"
    assert len(text) <= 1000, f"{len(text)} chars, gate cap is 1000"
    assert text.count("\n") >= 6, "card must run across several lines"
    for marker in ("Need:", "6:3:2", "1)", "2)", "3)", "4)", "Swaps:", "Pro tip:"):
        assert marker in text, f"missing {marker!r}"
    for amount, _item in NEED:
        assert amount in text, f"missing quantity {amount}"
    assert "http" not in text.lower(), "no links on a recipe card"
    assert all(ch.isprintable() or ch == "\n" for ch in text)
    return text


def main():
    text = validate(render())
    directory = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"Wrote {len(text)} chars to {path}")
    print(text)


if __name__ == "__main__":
    main()
