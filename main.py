"""Your Bus Drove Right Past Your Stop - the bus's own one-sentence excuse.

program/v1 entry: writes exactly one sentence to <output dir>/entry.txt.
The grader mounts /output (and also exposes it as MAKEFUN_OUTPUT_DIR).
"""

import os

EXCUSE = (
    "I clocked you waving both arms like an airport marshaller, honestly I did, "
    "but old Mr. Tanaka had just remembered his stop three blocks back, "
    "my mirror was fogged with everybody's wet coats, "
    "and this timetable already had me four minutes late to everywhere."
)


ABBREVIATIONS = ("Mr.", "Mrs.", "Ms.", "Dr.", "St.")


def check(text: str) -> None:
    """Fail loudly instead of writing an entry the gate or the brief would reject."""
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry must be 1 to 280 characters, got {len(text)}")
    if text != text.strip() or "\n" in text or "\r" in text or "  " in text:
        raise SystemExit("entry must be one line with no stray white space")
    body = text
    for abbr in ABBREVIATIONS:
        body = body.replace(abbr, abbr[:-1])
    enders = sum(body.count(mark) for mark in ".!?")
    if enders != 1 or body[-1] not in ".!?":
        raise SystemExit(f"entry must be exactly one sentence, found {enders} sentence endings")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    check(EXCUSE)
    # Fixed encoding and no newline translation: the same bytes on every run and locale.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
