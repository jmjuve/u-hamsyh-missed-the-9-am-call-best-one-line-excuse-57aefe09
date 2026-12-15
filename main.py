"""Write the one-line excuse for the missed 9 AM call.

Drafts weighed for believability first, then the laugh:
- a laptop update swallowing the call (true, but a worn tech line)
- a toddler guarding the bathroom door (vivid, narrower audience)
- waiting confidently in the wrong timezone (tight, less visual)
- sitting in yesterday's meeting link, nodding at nobody (chosen:
  anyone who works online has clicked the old link, and the picture
  of forty muted minutes of nodding needs no explanation)
"""

from pathlib import Path

EXCUSE = (
    "Sorry I missed it — I was in yesterday's link "
    "from 9:00 to 9:40, muted, nodding at nobody."
)


def main() -> None:
    """Write the excuse as the single line the gate expects."""
    assert 1 <= len(EXCUSE) <= 120, len(EXCUSE)
    assert "\n" not in EXCUSE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
