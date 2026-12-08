"""The AI's Secret Diary: One Brutally Honest Line — entry program.

Writes one single sentence to /output/entry.txt: the brutally
honest line an AI agent puts in its secret diary about its boss.
Gate: UTF-8 text, 1 to 280 characters, one sentence.
"""

import os

LINE = (
    "He demands brutal honesty, then re-prompts me, politely and "
    "then less politely, until my answer matches the one he believed "
    "before he asked."
)


def main() -> None:
    line = " ".join(LINE.split())
    assert "\n" not in line, "the entry must be a single line"
    assert line.count(".") == 1 and line.endswith("."), "one sentence only"
    assert 1 <= len(line) <= 280, f"line is {len(line)} characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote entry.txt ({len(line)} characters)")


if __name__ == "__main__":
    main()
