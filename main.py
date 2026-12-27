"""Taped to My Underside — one-line excuse from the router at 99%."""

import os

LINE = "I dropped you at 99% — the last 1% wanted the password you taped to my underside."


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
