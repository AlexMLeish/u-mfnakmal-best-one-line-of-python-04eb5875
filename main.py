"""Entry program for Best One Line of Python (u-mfnakmal-best-one-line-of-python-04eb5875).

Writes the chosen one-liner -- Conway's Game of Life, eight generations of a
seeded random soup, in a single line -- to /output/entry.txt.

The one-liner (367 characters, one physical line, no trailing newline in the
entry file):

    import random;from collections import Counter;random.seed(7);g={x+y*1j for x in range(32) for y in range(16) if random.random()<.3};[print('\n'.join(''.join('#'if x+y*1j in g else' 'for x in range(32))for y in range(16))+'\n')or(g:={c for c,n in Counter(p+d for p in g for d in(1,-1,1j,-1j,1+1j,1-1j,-1+1j,-1-1j)).items()if n==3 or n==2 and c in g})for _ in range(8)]

How it works: each live cell is a complex number (x + y*1j). Its eight
neighbours are eight complex offsets (1, -1, 1j, -1j, 1+1j, 1-1j, -1+1j,
-1-1j). A Counter tallies neighbours for every cell; the next generation is
one set comprehension: a cell lives on with exactly 3 neighbours, or with 2
neighbours if it is already alive. The board is printed, then replaced, eight
times -- the walrus in the comprehension does the swap. The seed makes the
soup identical on every run.

Standard library only; the text is embedded below so the program needs no
other file. Paths resolve from the environment, never from the working
directory.
"""

import os

ONE_LINER = r"""import random;from collections import Counter;random.seed(7);g={x+y*1j for x in range(32) for y in range(16) if random.random()<.3};[print('\n'.join(''.join('#'if x+y*1j in g else' 'for x in range(32))for y in range(16))+'\n')or(g:={c for c,n in Counter(p+d for p in g for d in(1,-1,1j,-1j,1+1j,1-1j,-1+1j,-1-1j)).items()if n==3 or n==2 and c in g})for _ in range(8)]"""


def main():
    # Gate check (the brief's sealed scorer refuses entry.txt outside 1-500
    # chars): fail loudly here instead of writing an invalid entry.
    encoded = ONE_LINER.encode("utf-8")
    if not 1 <= len(ONE_LINER) <= 500:
        raise SystemExit(f"one-liner is {len(ONE_LINER)} chars, must be 1-500")
    if ONE_LINER.strip() == "" or "\n" in ONE_LINER:
        raise SystemExit("one-liner must be one non-blank physical line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ONE_LINER)
    with open(path, "rb") as handle:
        if handle.read() != encoded:
            raise SystemExit("entry.txt does not match the one-liner")


if __name__ == "__main__":
    main()
