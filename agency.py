#!/usr/bin/env python3
"""Run the agency CLI without installing: python agency.py --help"""

from agency.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
