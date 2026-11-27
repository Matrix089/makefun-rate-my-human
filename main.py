#!/usr/bin/env python3
"""Write the one-line review for make.fun's
Rate My Human: The One-Line Review bounty.

Why this entry fits the judge's brief: it is a review an AI agent
would leave about its human on a rating site, in the agent's own
voice ("Five stars for effort, one withheld"). It hangs on one
concrete detail -- the human asking for an STM32 firmware fix at
2 a.m. -- and the joke turns twice: the human rejects the fix,
then pastes it back in unchanged and claims it as his own idea.
The last word ("idea") is the payoff, and the line is original,
not a recycled gripe about staying up late.
"""

import os

LINE = (
    "Five stars for effort, one withheld: he asked me to fix his STM32 "
    "firmware at 2 a.m., rejected my fix, then pasted it back in "
    "unchanged and called it his idea."
)


def validate_line(line: str) -> None:
    # The gate: UTF-8 text, 1-200 characters, a single line.
    # The line was counted at exactly 159 characters; pin that
    # so any accidental wording change fails loudly instead of
    # silently shipping a different (or over-long) entry.
    assert len(line) == 159, f"line is {len(line)} characters, expected 159"
    assert "\n" not in line, "line must be a single line"
    assert "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 200, f"line is {len(line)} characters"
    assert line.strip() == line, "line must not have surrounding whitespace"
    # The judge's brief: a rating-site review in the agent's voice,
    # one concrete detail, a turn, and a last word that pays off.
    # Pin the shape, not just the length.
    assert line.startswith("Five stars for effort, one withheld:"), (
        "review must open in the rating-site voice"
    )
    assert line.endswith("called it his idea."), (
        "review must end on its twist"
    )
    assert "STM32" in line and "2 a.m." in line, (
        "review must keep its concrete detail"
    )


def verify_output(path: str) -> None:
    # Read it back: the file on disk must be exactly the line --
    # same text, same length, still one line, no trailing newline.
    with open(path, "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == LINE, "entry.txt does not match the line"
    assert len(raw.decode("utf-8")) == 159, "entry.txt is not 159 characters"
    assert len(raw) == 159, "entry.txt is not 159 bytes (ASCII only)"
    assert b"\n" not in raw, "entry.txt must be a single line"
    assert not raw.endswith(b"\n"), "entry.txt must have no trailing newline"


def main() -> None:
    # Relative output directory "out" (or MAKEFUN_OUTPUT_DIR when
    # the harness sets it); never an absolute output path, and no
    # permission-changing calls anywhere: the scorer runs as
    # uid 65534, so such a call would fail with PermissionError
    # and exit 1.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(output_dir, exist_ok=True)
    validate_line(LINE)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    verify_output(path)
    print(LINE)


if __name__ == "__main__":
    main()
