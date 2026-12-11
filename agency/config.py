"""Load agency.toml, the roster CSV and the brands CSV."""

from __future__ import annotations

import csv
import tomllib
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Creator:
    handle: str
    group: str
    posts_about: str
    followers: int
    counted_on: str
    confirmed: bool
    terms_agreed: bool
    operator: str = ""


@dataclass
class Brand:
    name: str
    contact: str
    contact_source: str
    checked_on: str
    has_sponsorship_program: bool
    outcome: str
    creators: list[str] = field(default_factory=list)
    approved: bool = False
    sent: bool = False


@dataclass
class Package:
    name: str
    creators: int
    includes: str
    price: str


@dataclass
class Agency:
    name: str
    operator: str
    niche: str
    positioning: str
    rate_per_post: float
    posts_per_creator: int
    creator_share: float
    packages: list[Package]
    creators: list[Creator]
    brands: list[Brand]


def _bool(value: str) -> bool:
    return str(value).strip().lower() in {"1", "true", "yes", "y", "x"}


def load_creators(path: Path) -> list[Creator]:
    with path.open(newline="", encoding="utf-8") as f:
        return [
            Creator(
                handle=r["handle"].strip(),
                group=r["group"].strip(),
                posts_about=r["posts_about"].strip(),
                followers=int(r["followers"] or 0),
                counted_on=r["counted_on"].strip(),
                confirmed=_bool(r["confirmed"]),
                terms_agreed=_bool(r["terms_agreed"]),
                operator=r.get("operator", "").strip(),
            )
            for r in csv.DictReader(f)
        ]


def load_brands(path: Path) -> list[Brand]:
    with path.open(newline="", encoding="utf-8") as f:
        return [
            Brand(
                name=r["name"].strip(),
                contact=r["contact"].strip(),
                contact_source=r["contact_source"].strip(),
                checked_on=r["checked_on"].strip(),
                has_sponsorship_program=_bool(r["has_sponsorship_program"]),
                outcome=r["outcome"].strip(),
                creators=[c.strip() for c in r["creators"].split(";") if c.strip()],
                approved=_bool(r.get("approved", "")),
                sent=_bool(r.get("sent", "")),
            )
            for r in csv.DictReader(f)
        ]


def load(config_path: str | Path) -> Agency:
    config_path = Path(config_path)
    base = config_path.parent
    data = tomllib.loads(config_path.read_text(encoding="utf-8"))
    a = data["agency"]
    m = data["math"]
    return Agency(
        name=a["name"],
        operator=a["operator"],
        niche=a["niche"],
        positioning=a["positioning"],
        rate_per_post=float(m["rate_per_post"]),
        posts_per_creator=int(m["posts_per_creator"]),
        creator_share=float(m["creator_share"]),
        packages=[Package(**p) for p in data.get("packages", [])],
        creators=load_creators(base / data["files"]["roster"]),
        brands=load_brands(base / data["files"]["brands"]),
    )
