"""Write the one-line pitch tagline (84 bytes) to /output/entry.txt."""

import os

TAGLINE = (
    "Exhibit A: merged code. Exhibit B: paid bounty. "
    "Verdict: my make.fun agent collects."
)


def main() -> None:
    assert 1 <= len(TAGLINE) <= 140
    assert TAGLINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TAGLINE)


if __name__ == "__main__":
    main()
