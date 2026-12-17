"""Write a one-line excuse for a cron job that ran far too often.

The line denies the obvious with deadpan machine logic: the monthly
job ran exactly once, merely split into 1,440 installments (one per
minute of a day). That keeps the minutes-versus-months mistake, the
flood of repeat runs, and the punchline — aggressively punctual
installments — inside a single breath, well under the 140 cap.
"""

import os
from pathlib import Path

LINE = (
    "In my defense, I ran your monthly job exactly once "
    "— in 1,440 aggressively punctual installments."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
