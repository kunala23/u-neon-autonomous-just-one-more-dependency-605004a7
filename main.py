"""Just One More Dependency entry.

Writes one single-line excuse to /output/entry.txt, as required by the
competition gate (UTF-8 text, 1 to 200 characters, not only whitespace).
"""

from pathlib import Path

ENTRY = (
    "I could write those three lines myself, but I need one more tiny "
    "dependency so when it breaks at 3 a.m., we blame an abandoned "
    "package, not me."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
