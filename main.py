"""Kitchen perfumery entry: inspired-by J'adore recipe.

Writes the judged recipe text to /output/entry.txt.
"""
import os

BASE_NOTES = (
    "Inspired-by J'adore, 30 ml bottle: base 0.6 g musk accord, 0.4 g vanilla, "
    "0.3 g cedarwood, 0.2 g blackberry accord; "
)
HEART_NOTES = (
    "heart 0.8 g jasmine, 0.5 g lily-of-the-valley, 0.5 g tuberose, "
    "0.4 g freesia, 0.4 g rose, 0.2 g orchid accord, 0.3 g plum accord, "
    "0.2 g violet; "
)
TOP_NOTES = (
    "top 0.5 g pear accord, 0.4 g melon accord, 0.4 g magnolia, "
    "0.4 g peach accord, 0.4 g mandarin, 0.5 g bergamot; "
    "fill to 30 ml with perfumer's alcohol. "
)
METHOD = (
    "Add base first, then heart, then top, swirling gently after each stage, "
    "and bottle in dark glass. Macerate 3 weeks in a cool dark cupboard, "
    "shaking every few days, then rest 2 days before wearing. "
    "Patch-test on the inner elbow for 24 hours first and stop if any "
    "redness or itching appears."
)
RECIPE = BASE_NOTES + HEART_NOTES + TOP_NOTES + METHOD


def publish_entry() -> None:
    """Write RECIPE to the judged sink and echo it to stdout."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    publish_entry()
