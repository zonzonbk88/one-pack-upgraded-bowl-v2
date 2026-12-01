"""One Pack, One Seriously Upgraded Bowl — miso-butter upgrade.

Writes one complete recipe for upgrading a single pack of instant
noodles to /output/entry.txt and enforces the 1-1000 character gate.
Stdlib only, deterministic, no network, no reads outside the repo.
"""

import os

ENTRY = """MISO-BUTTER UPGRADE — 1 PACK
Broth boost: 1 tbsp white miso, 15 g butter, 1 tsp chilli oil, 1 tsp rice vinegar, half the seasoning sachet.
Protein & veg: 1 egg, 60 g sliced mushrooms, 2 spring onions, 1 tsp sesame seeds.
1. Boil 400 ml water in a pan. Add noodles; cook 2 min on medium heat.
2. Stir in half the sachet, the miso and mushrooms; cook 1 min more.
3. In a second small pan of boiling water, cook the egg 6 min; cool under cold water, peel, halve.
4. Take noodles off the heat. Stir in butter, chilli oil and vinegar until glossy.
5. Bowl the noodles, pour over the broth, top with egg, spring onions and sesame. Eat at once.
Variations: swap mushrooms for 60 g frozen peas and sweetcorn; swap miso for 1 tbsp peanut butter plus a squeeze of lime.
Tips: half the sachet keeps salt in check and lets the miso shine; stir butter in off the heat so it turns glossy, not greasy; eat within 5 minutes — noodles drink broth fast and go soggy."""


def main():
    text = ENTRY.strip("\n")
    assert text, "entry must not be empty"
    assert not text.isspace(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 1000, (
        "entry is %d chars, must be 1-1000" % len(text)
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote /output/entry.txt (%d chars)" % len(text))


if __name__ == "__main__":
    main()
