"""One Line From a Houseplant That Has Given Up.

Why it lands: houseplants are supposed to lean toward the light, so
leaning toward the trash can is a quiet, visual surrender. The final
"it gets me" gives the plant a deadpan, almost grateful resignation —
it has not just given up on growing, it has found emotional support
in the bin.
"""

import os

LINE = (
    "I used to reach for the sun. Now I lean toward the trash can. "
    "It's closer, and honestly, it gets me."
)

MAX_CHARS = 160


def emit() -> str:
    assert LINE.strip() == LINE and LINE, "entry must be non-empty, unpadded"
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry is {len(LINE)} chars, allowed range is 1-{MAX_CHARS}"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)}/{MAX_CHARS} chars)")
    return LINE


if __name__ == "__main__":
    emit()
