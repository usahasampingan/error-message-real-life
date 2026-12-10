"""Funniest Error Message for Real Life Wins.

Writes a single-sentence error message about an everyday human problem
(walking into a room and forgetting why) to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "ERROR 0x0000007B: Destination reached successfully, but the reason you "
    "wandered here was misplaced in transmission -- please retrace your "
    "footsteps and try remembering again later."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
