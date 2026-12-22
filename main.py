"""Write the J'adore-inspired perfume recipe and print it to stdout."""

from pathlib import Path

ENTRY_PATH = Path("/output/entry.txt")

BOTTLE = "Inspired-by J'adore, 30 ml bottle:"
BASE_BLEND = (
    "base 0.6 g musk accord, 0.4 g vanilla, "
    "0.3 g cedarwood, 0.2 g blackberry accord;"
)
HEART_BLEND = (
    "heart 0.8 g jasmine, 0.5 g lily-of-the-valley, 0.5 g tuberose, "
    "0.4 g freesia, 0.4 g rose, 0.2 g orchid accord, 0.3 g plum accord, "
    "0.2 g violet;"
)
TOP_BLEND = (
    "top 0.5 g pear accord, 0.4 g melon accord, 0.4 g magnolia, "
    "0.4 g peach accord, 0.4 g mandarin, 0.5 g bergamot;"
)
DIRECTIONS = (
    "fill to 30 ml with perfumer's alcohol. "
    "Add base first, then heart, then top, swirling gently after each stage, "
    "and bottle in dark glass. Macerate 3 weeks in a cool dark cupboard, "
    "shaking every few days, then rest 2 days before wearing."
)
PATCH_TEST = (
    "Patch-test on the inner elbow for 24 hours first and stop if any "
    "redness or itching appears."
)


def main() -> None:
    entry = " ".join(
        (BOTTLE, BASE_BLEND, HEART_BLEND, TOP_BLEND, DIRECTIONS, PATCH_TEST)
    )
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_bytes((entry + "\n").encode("utf-8"))
    print(entry)


if __name__ == "__main__":
    main()
