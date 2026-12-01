#!/usr/bin/env python3
"""Entry for 'One Pack, One Seriously Upgraded Bowl' (make.fun), v2.

Writes one complete recipe to /output/entry.txt: a miso-butter upgrade of
one single pack of instant noodles, with exact amounts for the broth boost,
protein, vegetables, egg and toppings, timed cooking steps with heat levels,
two variations and three tips for a bowl that stays rich, balanced and not
soggy. Standard library only, no network, no reads outside the repo.

This is a fresh re-authoring in this session (the v1 build's repo and
session pre-date the bounty opening and cannot be entered). The concept —
miso-butter with a runny egg — is re-derived in
one-pack-upgraded-bowl-v2-candidates.md: it won the pairwise concept
tournament, the polish round, and the round-1 stress test against three
decent baselines. The recipe text below was written fresh here, in this
session, and revised in an edit round after a first run.
"""

import os

ENTRY = """MISO-BUTTER UPGRADE — ONE PACK

One pack instant noodles, any flavour. Broth boost: 1 tbsp white miso paste, 15 g butter, 1 tsp soy sauce. Protein: 1 egg. Vegetables: 60 g sliced mushrooms, 2 spring onions, sliced. Toppings: 1 tsp chilli oil, 1 tsp sesame seeds.

1. Boil 400 ml water on high. Add the noodle block and the flavour sachet; cook 2 minutes, stirring once.
2. Add mushrooms; cook 1 minute on medium.
3. Crack the egg into a cup, slide it in gently, cover, cook 2 minutes on low for a runny yolk.
4. Off the heat, stir in miso, butter and soy until creamy. Rest 30 seconds.
5. Pour into a bowl; top with spring onions, chilli oil and sesame seeds. Eat at once.

Variations: (1) swap the egg for 80 g leftover chicken, sliced; (2) swap mushrooms for 60 g frozen peas plus half a lime, juiced.

Tips: (1) noodles slightly underdone — they finish in the hot broth; (2) never boil miso, heat dulls it; (3) butter goes in off the heat, so the broth stays glossy, not greasy."""


def validated_entry():
    """Return the entry text after enforcing every bounty gate."""
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "entry must have no leading/trailing whitespace"
    return ENTRY


def write_entry(path="/output/entry.txt"):
    """Write the validated text to path and self-check what landed on disk."""
    text = validated_entry()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Self-check: re-read the file and require an exact match, so a
    # truncated or mangled write can never pass silently.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "output file does not match the validated entry"
    return text


def main():
    write_entry()


if __name__ == "__main__":
    main()
