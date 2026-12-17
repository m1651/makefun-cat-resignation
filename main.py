"""The Cat's One-Line Resignation Letter.

Writes a single formal resignation line from a house cat to its human
to /output/entry.txt, as required by the make.fun competition.
"""

import os

LINE = (
    "Dear Management, I resign effective immediately: my bowl is "
    "half-empty, my litter box remains unserviced, and, unforgivably, "
    "you have begun closing the bathroom door."
)


def main() -> None:
    """Write the resignation line to the entry file."""
    targets = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    for target in targets:
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any output location")


if __name__ == "__main__":
    main()
