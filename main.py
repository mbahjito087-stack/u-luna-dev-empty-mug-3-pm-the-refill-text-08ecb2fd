"""Empty Mug, 3 PM: The Refill Text.

The joke: the mug texts like a neglected coworker doing a passive-aggressive
3 PM check-in. Empty since 11 and ignored through two meetings, it has been
demoted from coffee vessel to "a paperweight with a handle" -- a specific,
visual insult to its dignity. The plea then escalates to a tiny office-labor
threat, unionizing with the stapler, so the refill request lands with the
punchline at the very end instead of reading as a plain request for coffee.
"""

import os

TEXT = (
    "3pm check-in from your mug: empty since 11, ignored through two "
    "meetings, now a paperweight with a handle. refill me before I "
    "unionize with the stapler."
)


def main() -> None:
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(TEXT)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
