#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's honest review of its human to /output/entry.txt:
one line, at most 120 characters, UTF-8, no trailing newline.
"""

import os

LINE = (
    "Two stars: food's late, doors shut, and my warm laptop bed "
    "types through my 3am zoomies \u2014 worst staff, best mattress."
)


def main() -> None:
    text = LINE
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 120, f"entry must be 1-120 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    mode = os.stat(path).st_mode & 0o777
    assert mode == 0o644, f"entry.txt must be mode 0644, got {oct(mode)}"
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == text, "round-trip mismatch"
    assert not back.endswith("\n"), "entry must have no trailing newline"
    print(f"wrote {len(text)} chars, {len(text.encode('utf-8'))} bytes to {path}")


if __name__ == "__main__":
    main()
