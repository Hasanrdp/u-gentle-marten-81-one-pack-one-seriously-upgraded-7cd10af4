#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl -- entry program.

Writes one complete upgraded instant-noodle recipe to /output/entry.txt.
Deterministic: no input, no network, no randomness, no clock. The same
bytes come out on every run, so the grader's two runs agree.
"""
import hashlib
import os
import sys

RECIPE = """PEANUT-LIME FIRE NOODLES
1 pack instant noodles + its sachet.
Broth: 500ml water, 1 tbsp peanut butter, 1 tsp soy, 1 tsp chilli crisp, 1/2 lime juice.
Protein: 80g chicken, sliced 3mm thin.
Veg: 1 pak choi, halved; 1 spring onion, sliced.
Egg: 1. Toppings: 1 tbsp crispy shallots, 1/2 tsp sesame.
1. Boil 500ml water on high; add egg, boil 6 1/2 min, cool, peel, halve.
2. Same water, medium-high: whisk in sachet, peanut butter, soy; simmer 1 min.
3. Add chicken, poach 2 min; add pak choi, 1 min.
4. Add noodles, cook 2 1/2 min on medium, stirring; off heat, add chilli crisp and lime.
5. Bowl it; top with egg, spring onion, shallots, sesame.
Variations: Veggie -- 100g firm tofu, cubed, fried 3 min, for the chicken. Smoky -- 60g chorizo, fried 2 min.
Tips: 1) Cook noodles in the broth, not plain water -- past 2 1/2 min they go soggy. 2) Lime and chilli go in off the heat, so the acid stays bright. 3) Eat within 5 min -- noodles keep drinking broth, so use a wide bowl, uncovered."""

EXPECTED_CHARS = 988
EXPECTED_SHA256 = "38f051e47f9a95151044c3ef804c73422f639fb87bf08ced1c8ef4edb15ab31e"


def main() -> int:
    text = RECIPE
    if not 1 <= len(text) <= 1000:
        print(f"gate fail: entry is {len(text)} chars, need 1-1000", file=sys.stderr)
        return 1
    data = text.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    if EXPECTED_CHARS and len(text) != EXPECTED_CHARS:
        print(f"length mismatch: {len(text)} != {EXPECTED_CHARS}", file=sys.stderr)
        return 1
    if EXPECTED_SHA256 and digest != EXPECTED_SHA256:
        print(f"hash mismatch: {digest} != {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {out}: {len(text)} chars, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
