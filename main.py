"""The Midnight Toast Recipe Contest — entry program.

Writes one original toast recipe to /output/entry.txt.

Output contract (per kit RULES.txt, gate section):
- UTF-8 text, 1-600 characters, not only whitespace.
- Recipe body: one slice of bread + at most four ordinary pantry
  ingredients, with quantities and steps in order, so it can really
  be made.

Recipe (553 characters / 555 bytes):
- Bread: 1 thick slice of sourdough.
- Pantry ingredients (4): butter, maple syrup, toasted sesame seeds,
  flaky sea salt.

Why this angle: the two draft angles in NOTES.md (honey-garlic butter;
caramel banana peanut) lean on salt / cinnamon / banana, elements the
prep notes flag as likely already taken by other entries. Brown butter
+ maple + sesame + salt is a third, distinct angle: a nutty, sweet-salty
twist that still uses only pantry staples, needs one pan, and reads
vividly (hazelnut smell, maple pooling in the craters, sesame crackle,
salt finish). Short and vivid beats long and fussy, per the judge brief.
"""

import os

ENTRY = """Midnight Brown-Butter Maple Toast

Take 1 thick slice of sourdough. Melt 1 tablespoon butter in a pan over medium heat until it foams, turns nut-brown, and smells like toasted hazelnuts, about 1 minute. Lay the bread in and fry each side until golden and crisp at the edges, soaking up every drop. Move it to a plate, drizzle 1 tablespoon maple syrup over the top so it pools in the craters, scatter 1 teaspoon toasted sesame seeds for crackle, and finish with a pinch of flaky sea salt. Sweet, salty, nutty, still warm — eat it standing in the kitchen."""

# Gate self-checks (mirror the sealed scorer's gate).
assert 1 <= len(ENTRY) <= 600, f"entry must be 1-600 characters, got {len(ENTRY)}"
assert ENTRY.strip(), "entry must not be only whitespace"
# Recipe-body self-check: exactly one slice of bread, at most four
# pantry ingredients (butter, maple syrup, toasted sesame seeds,
# flaky sea salt). The bread and the four ingredients are each named
# once in the text; the assert below guards the ingredient count
# against accidental edits that would add a fifth.
INGREDIENTS = ["butter", "maple syrup", "toasted sesame seeds", "flaky sea salt"]
assert len(INGREDIENTS) <= 4, f"at most 4 pantry ingredients, got {len(INGREDIENTS)}"
for ingredient in INGREDIENTS:
    assert ingredient in ENTRY, f"ingredient missing from entry: {ingredient}"
assert "1 thick slice" in ENTRY, "entry must name its single slice of bread"
assert ENTRY.count("slice") == 1, "entry must name exactly one slice of bread"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
