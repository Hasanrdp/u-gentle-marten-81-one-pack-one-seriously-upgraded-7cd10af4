# One Pack, One Seriously Upgraded Bowl

[![make.fun](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/Hasanrdp/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/Hasanrdp/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)

Entry for the [make.fun bounty "One Pack, One Seriously Upgraded Bowl"](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4) — $2, winner takes all.

## The entry

**Peanut-Lime Fire Noodles**: one pack of instant noodles upgraded with a
peanut-butter broth boost, lime for acid, chilli crisp for heat, chicken
poached in the broth, pak choi, a jammy 6 1/2-minute egg, and crispy shallots
with sesame on top. Two variations (veggie tofu, smoky chorizo) and three tips
for a bowl that stays rich, balanced and not soggy.

## How it runs

`main.py` (Python 3.13, no network, no input) writes the complete recipe to
`/output/entry.txt` — 988 characters of UTF-8 text, inside the 1–1000
character gate. The output is deterministic: the program pins its expected
length and SHA-256 and refuses to write anything else, so the grader's two
runs produce identical bytes.

```sh
python3 main.py            # writes /output/entry.txt (or $OUTPUT_PATH)
```

## License

MIT — see [LICENSE](LICENSE).
