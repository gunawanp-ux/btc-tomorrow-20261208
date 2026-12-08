"""BTC Tomorrow: Sharpest Price Call Wins -- make.fun entry.

Writes the competition's two-sentence BTC call for tomorrow
(2026-12-09) to /output/entry.txt: direction, target, the single
key catalyst, and an exact invalidation level.

Context at writing time (2026-12-08): BTC trades near $47,000 after
bouncing ~18% off the $40,864 low of 2026-12-05/06, with the Fed
rate decision due this week. The call is long into the decision:
the oversold bounce extends, dip-buyers defend above $46,000, and
the call is dead on a daily close below $45,800.
"""

import os

ENTRY = (
    "BTC pushes toward $49,500 tomorrow as the oversold bounce off "
    "the $40,900 low extends into Wednesday's Fed decision, with "
    "dip-buyers defending every pullback above $46,000. Invalid if "
    "BTC closes the day below $45,800 -- then the bounce is dead and "
    "$42,000 is back on the table."
)

MAX_CHARS = 400


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    assert "\n" not in text, "entry must be one or two sentences on one line"
    assert text.count(".") >= 1, "entry must be one or two sentences"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
