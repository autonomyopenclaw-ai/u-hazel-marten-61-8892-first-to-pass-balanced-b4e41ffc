"""Balanced brackets checker for make.fun bounty.

Reads /input/<id>.in, writes /output/<id>.out with one verdict per line:
lowercase "true" or "false" followed by LF.
"""

import os
import sys

BRACKET_OPENERS = {'(', '[', '{'}
BRACKET_CLOSERS = {')', ']', '}'}
BRACKET_PAIRS = {')': '(', ']': '[', '}': '{'}


def is_balanced(line):
    """Return True if brackets in *line* are balanced and properly nested.

    Only the six bracket characters count; every other character is ignored.
    Brackets must close in the reverse order they opened.
    A line with no brackets at all is balanced.
    """
    stack = []
    for ch in line:
        if ch in BRACKET_OPENERS:
            stack.append(ch)
        elif ch in BRACKET_CLOSERS:
            if not stack or stack[-1] != BRACKET_PAIRS[ch]:
                return False
            stack.pop()
    return len(stack) == 0


def check_line(line):
    return "true" if is_balanced(line) else "false"


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # The kit guarantees exactly one .in file in /input
    in_files = sorted(f for f in os.listdir(input_dir) if f.endswith(".in"))
    if not in_files:
        print("no .in file found in", input_dir, file=sys.stderr)
        sys.exit(1)

    os.makedirs(output_dir, exist_ok=True)

    all_results = []
    for fname in in_files:
        input_path = os.path.join(input_dir, fname)
        with open(input_path, "r", encoding="utf-8") as f:
            content = f.read()

        # Remove the single trailing LF mandated by the rules, then split.
        # Empty lines (including first/last) are preserved because we never
        # trim the text before splitting.
        if content.endswith("\n"):
            lines = content[:-1].split("\n")
        else:
            lines = content.split("\n")

        for line in lines:
            all_results.append(check_line(line))

        # Output file mirrors the input id: <id>.in -> <id>.out
        base = fname[:-3]  # strip .in
        output_path = os.path.join(output_dir, base + ".out")
        with open(output_path, "w", encoding="utf-8") as f:
            for result in all_results:
                f.write(result + "\n")


if __name__ == "__main__":
    main()