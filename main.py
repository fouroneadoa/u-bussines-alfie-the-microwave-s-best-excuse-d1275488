"""The Microwave's Best Excuse - entry program.

Writes one line (the microwave's excuse) to entry.txt.
Standard library only. Output goes to MAKEFUN_OUTPUT_DIR first,
falling back to OUT_DIR. Never deletes the output directory.
"""

import os

LINE = (
    "I spun your soup 12 full turns in 90 seconds and it stayed cold, "
    "so I have filed a formal complaint with the soup."
)

MAX_CHARS = 280


def main():
    line = LINE.strip()
    # Guards: exactly one line, inside the cap, plain ASCII.
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, "entry must be 1-280 characters"
    assert all(ord(ch) < 128 for ch in line), "entry must be plain ASCII"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise RuntimeError("neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
