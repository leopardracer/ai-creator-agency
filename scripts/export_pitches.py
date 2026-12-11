"""Collect every approved brand's DM and email into one file you can read top to bottom.

Usage: python scripts/export_pitches.py agency.toml > pitches.md
Nothing is sent. This only prints.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from agency.config import load  # noqa: E402
from agency.render import outreach  # noqa: E402


def main(config: str) -> None:
    agency = load(config)
    for b in agency.brands:
        if not b.approved:
            continue
        print(f"## {b.name}  ({'sent' if b.sent else 'approved, not sent'})\n")
        print("### DM\n\n```\n" + outreach(agency, b, "dm").strip() + "\n```\n")
        print("### Email\n\n```\n" + outreach(agency, b, "email").strip() + "\n```\n")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "agency.toml")
