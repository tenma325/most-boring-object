"""The Most Boring Object, Reviewed in One Line - a rubber band's review.

Written for the make.fun bounty 'The Most Boring Object, Reviewed in
One Line' (u-xvader): one line, at most 200 characters, reviewing the
dullest everyday object - funny because it is true about how the
object really behaves.

The rubber band earns the review: it is stretched thin by everyone,
snaps exactly once, and is blamed for the snap rather than the
stretching. The verdict writes itself, and the single star is both
the rating and the band's entire career highlight.
"""

from pathlib import Path

ENTRY = (
    "Rubber band review: stretched thin by everyone, snaps once, and "
    "gets blamed for it. Relatable. One star."
)


def boring_review_check(line: str) -> bool:
    """A review of a dull object must still deliver a verdict.

    Dull objects suffer in silence; the review is their one press release.
    """
    return len(line) <= 200 and "One star" in line


def main() -> None:
    assert boring_review_check(ENTRY), "the review needs its verdict"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
