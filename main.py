"""Write the cold-email subject-line formula and filled example to /output/entry.txt."""
import os

ENTRY = (
    "Formula: Can [Company] cut [process] from [current] to [target]?\n"
    "Example: Can Harbor Foods cut month-end close from 6 days to 1?"
)

MIN_CHARS, MAX_CHARS = 1, 280


def main() -> None:
    text = ENTRY.strip()
    assert MIN_CHARS <= len(text) <= MAX_CHARS, len(text)
    assert text.strip(), "the gate refuses blank text"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
