"""Ten integer witnesses. Run with Python 3.9+ from any directory."""
from math import comb
from pathlib import Path
import re

# External targets from Table 1 of the accompanying note. A file cannot
# choose its own parameters or replace a missing case with an easier one.
# n, k, scope, sum of final marks
CASES = (
    (10, 5, 161, 1520), (11, 5, 178, 1848), (12, 5, 194, 2196),
    (13, 5, 211, 2587), (14, 5, 228, 3010), (15, 5, 246, 3480),
    (12, 6, 297, 3432), (14, 6, 349, 4704), (15, 6, 372, 5370),
    (12, 7, 429, 5016),
)


def check(text, n, k, scope, total):
    lines = text.splitlines()
    if len(lines) != n+1 or lines[0] != str(n):
        raise ValueError("wrong header or row count")
    owner = {}
    last = []
    outer, cross = [], []
    for index, line in enumerate(lines[1:], 1):
        tokens = line.split()
        if len(tokens) != k+1 or any(not re.fullmatch(r"[0-9]+", t) for t in tokens):
            raise ValueError(f"row {index}: expected {k+1} unsigned decimals")
        row = [int(t) for t in tokens]
        if row[0] != 0 or row[-1] > scope:
            raise ValueError(f"row {index}: endpoints")
        last.append(row[-1])
        # Every positive difference is a sum of consecutive gaps.
        gaps = [y-x for x,y in zip(row, row[1:])]
        if min(gaps) <= 0:
            raise ValueError(f"row {index}: marks out of order")
        for start in range(k):
            d = 0
            for stop in range(start, k):
                d += gaps[stop]
                now = (index, start, stop+1)
                if d in owner:
                    raise ValueError(f"distance {d} at {owner[d]} and {now}")
                owner[d] = now
        outer += [gaps[0], gaps[-1]]
        cross += [row[j]-row[i] for j in (k-1, k) for i in (0, 1)]
    if len(owner) != n*comb(k+1, 2) or (max(last), sum(last)) != (scope, total):
        raise ValueError("incorrect distance count, scope or length sum")
    # Additional observation in the note, beyond the DTS definition.
    if sorted(outer) != list(range(1, 2*n+1)):
        raise ValueError("incorrect outer gaps")
    if sorted(cross) != list(range(scope-4*n+1, scope+1)):
        raise ValueError("incorrect cross distances")
    return [d for d in range(1, scope+1) if d not in owner]


def main():
    folder = Path(__file__).resolve().with_name("rulers")
    for n,k,m,s in CASES:
        data = (folder/f"n{n}-k{k}.txt").read_text(encoding="ascii")
        leave = check(data,n,k,m,s)
        print(f"({n},{k}) M={m} S={s} distinct={m-len(leave)} omitted=", *leave)
    print("PASS: 10 constructions")


if __name__ == "__main__":
    main()
