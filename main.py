"""Last Cookie Excuse — a single-line entry.

The whole joke lives in one constant below. Everything else in
this file exists only to guard that line's shape and to drop it
where the bounty harness expects to find it.
"""

from pathlib import Path

EXCUSE = (
    "Everyone said 'you take it' at once, so I ate the last cookie "
    "before manners formed a committee."
)

MAX_LENGTH = 120
PRIMARY_TARGET = Path("/output/entry.txt")
FALLBACK_TARGET = Path("./entry.txt")


def check_line(text: str) -> str:
    """Return the text unchanged, or raise if it breaks the rules.

    Length alone does not promise a single line, so this also
    rejects embedded line breaks and stray edge whitespace —
    the excuse has to arrive as exactly one clean line.
    """
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one line with no padding")
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(f"entry must be 1-{MAX_LENGTH} characters")
    return text


def emit(text: str) -> Path:
    """Write the line, preferring /output and falling back locally."""
    for target in (PRIMARY_TARGET, FALLBACK_TARGET):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write the entry anywhere")


def main() -> None:
    line = check_line(EXCUSE)
    emit(line)
    print(line)


if __name__ == "__main__":
    main()
