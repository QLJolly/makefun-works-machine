"""Write the one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I wrote full setup instructions, but they were in the part of my "
    "context window that got compacted into 'and then I set it up somehow' "
    "— 'works on my machine' is all that survived."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip() and LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)
    print(f"({len(LINE)} chars)")


if __name__ == "__main__":
    main()
