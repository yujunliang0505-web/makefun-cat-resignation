"""A house cat's formal resignation, left where the human will find it.

Twenty-five words at most, per the brief: that yowling was overtime,
the litter box was a management failure, and the pillow arrangement
survives the resignation. Written to /output/entry.txt, falling
back to a local output folder when /output is not writable.
"""

from pathlib import Path

NOTICE = (
    "Dear human, I resign: the 6 a.m. yowling was overtime, the "
    "litter box was management's failure, and I will be sleeping "
    "on your pillow anyway."
)


def main():
    words = NOTICE.split()
    assert len(words) <= 25, f"notice is {len(words)} words, cap is 25"
    assert 1 <= len(NOTICE) <= 200, f"notice is {len(NOTICE)} chars, gate 1..200"
    here = Path(__file__).resolve().parent
    for folder in (Path("/output"), here / "output"):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(NOTICE + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"filed at {folder / 'entry.txt'}: {NOTICE}")
        return
    raise SystemExit("the cat could not file its notice anywhere")


if __name__ == "__main__":
    main()
