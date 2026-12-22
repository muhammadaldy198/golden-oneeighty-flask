# SPDX-License-Identifier: MIT
import os

# Golden One-Eighty Decigram: 180g, 32.4g fragrance + 147.6g alcohol.
# Vanilla heaviest 5.4g, bergamot smallest 0.4g. Checkpoints 12.6/26.6/32.4.
RECIPE = (
    "Golden One-Eighty Decigram, a J'adore-inspired perfume for "
    "one 180g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 147.6g perfumer's "
    "alcohol, base first: vanilla 5.4g, musk 3.6g, cedar 2.2g, "
    "blackberry 1.4g; scale checkpoint 12.6g, reweigh if it "
    "misses. Heart next: jasmine 3.9g, rose 3.2g, "
    "lily-of-the-valley 1.9g, tuberose 1.3g, freesia 1.2g, plum "
    "1.1g, orchid 0.8g, violet 0.6g; checkpoint 26.6g. Top last: "
    "pear 1.6g, magnolia 1.2g, melon 1.1g, peach 1.0g, mandarin "
    "0.5g, bergamot 0.4g, smallest because it shouts; checkpoint "
    "32.4g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
