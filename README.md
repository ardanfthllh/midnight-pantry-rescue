# Midnight Pantry Rescue Recipe Cards

[![make.fun · u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/ardanfthllh/midnight-pantry-rescue/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/ardanfthllh/midnight-pantry-rescue/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

Entry for the make.fun competition **Midnight Pantry Rescue Recipe
Cards** ($2, top five places paid): one structured recipe card for a
real late-night dish built from pantry staples — midnight
peanut-chilli noodles with frozen peas, exact grams and millilitres,
a stated sauce ratio, four timed steps, swaps for missing staples
and one pro tip about emulsifying peanut sauce.

## The entry

> MIDNIGHT PEANUT-CHILLI NOODLES (1 bowl, 10 min)
> Need: 100g spaghetti or instant noodles; 80g frozen peas; 30g peanut butter; 15ml soy sauce; 10ml rice vinegar; 5g sugar; 5ml sesame oil; 2g chilli flakes; 5g grated garlic (1 clove); 5g salt.
> Sauce ratio: peanut butter:soy:vinegar = 6:3:2.
> 1) Boil noodles in 1L water + salt, 1 min less than the packet says; peas in for the last 2 min.
> 2) Meanwhile whisk peanut butter, soy, vinegar, sugar, oil, chilli and garlic in your eating bowl to a thick paste.
> 3) Save 80ml cooking water; drain; tip noodles and peas onto the paste with 45ml of the hot water.
> 4) Toss hard 30 sec until glossy and clinging; loosen with extra water 15ml at a time if tight. Eat from the bowl.
> Swaps: no peas, 80g drained canned corn; no peanut butter, 30g tahini + 5g extra sugar.
> Pro tip: clumpy for the first 10 sec is normal - keep tossing; hot starchy water emulsifies it. Cold water turns peanut butter to glue.

## How it works

`main.py` (Python 3.13, standard library only, no network) renders
the card above from structured ingredient and step data, validates
it against the brief, and writes it to `entry.txt` in the output
folder (`OUTPUT_DIR` or `MAKEFUN_OUTPUT_DIR`, default `/output`).
The folder is created if missing and never deleted, because the
grader mounts it.

## Run locally

```sh
OUTPUT_DIR=./output python3 -P -s main.py
cat ./output/entry.txt
```

## Gate notes

- Output is 939 characters (brief: 600–950, gate cap: 1000),
  across 9 lines.
- Ingredients carry exact quantities in grams and millilitres, and
  the sauce ratio is stated as 6:3:2 so a tired cook can scale it.
- Four numbered steps give water volume, timings and the exact
  amount of noodle water to add back (45ml, then 15ml at a time).
- One pro tip covers the real failure mode: peanut sauce seizing
  before the hot starchy water emulsifies it.
- Deterministic: two runs write byte-identical `entry.txt`.
- Standard library only, no network, no input data files.

## License

MIT — see [LICENSE](LICENSE).
