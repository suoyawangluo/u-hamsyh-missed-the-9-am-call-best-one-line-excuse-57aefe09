"""Write the one-line excuse for missing the 9 AM call to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I missed the 9 AM call: my key snapped in the door at 8:52, "
    "so I watched 9 AM from the wrong side of it."
)


def main() -> None:
    # Gate check: one line of 1-120 characters, not only white space.
    assert "\n" not in EXCUSE
    assert 1 <= len(EXCUSE) <= 120
    assert EXCUSE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
