"""Why every variable is now data2: security through sameness."""

from pathlib import Path

LINE = "Renaming everything to data2 was a security measure: attackers cannot target variables they cannot tell apart. Neither can we. Trade-offs."


def main() -> None:
    # Gate: one line, 1-200 characters, nothing else.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
