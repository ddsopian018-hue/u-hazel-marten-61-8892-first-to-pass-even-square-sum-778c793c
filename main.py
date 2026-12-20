#!/usr/bin/env python3
"""Sum of squares of the even integers on one input line.

Reads the single .in file from MAKEFUN_INPUT_DIR (fallback /input),
writes the answer to the matching .out file in MAKEFUN_OUTPUT_DIR
(fallback /output).

Parity is decided from each token's last byte, so odd integers —
including 1,000-digit ones — are never parsed. Even integers go
through Python's exact big ints, so squares and the sum are exact
at any size the brief allows.
"""

import os


def solve(data):
    total = 0
    # Repeated values are common in the test shapes; caching each
    # distinct even token's square turns repeats into a dict lookup
    # instead of a fresh big-int parse and multiply.
    squares = {}
    for token in data.split():
        if token[-1] in b"02468":
            square = squares.get(token)
            if square is None:
                value = int(token)
                square = value * value
                squares[token] = square
            total += square
    return total


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [n for n in os.listdir(input_dir) if n.endswith(".in")]
    names.sort()
    os.makedirs(output_dir, exist_ok=True)
    for name in names:
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = solve(data)
        out_path = os.path.join(output_dir, name[:-3] + ".out")
        with open(out_path, "w") as handle:
            handle.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
