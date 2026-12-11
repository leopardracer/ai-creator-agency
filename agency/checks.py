"""Guardrail checks. Run before anything goes in front of a brand."""

from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass
from datetime import date

from .config import Agency

EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
STALE_AFTER_DAYS = 14


@dataclass
class Finding:
    level: str  # "block" or "warn"
    subject: str
    message: str

    def __str__(self) -> str:
        icon = "BLOCK" if self.level == "block" else "WARN "
        return f"[{icon}] {self.subject}: {self.message}"


def _age_days(iso: str, today: date) -> int | None:
    try:
        return (today - date.fromisoformat(iso)).days
    except ValueError:
        return None


def run(agency: Agency, today: date | None = None) -> list[Finding]:
    today = today or date.today()
    out: list[Finding] = []
    handles = {c.handle for c in agency.creators}

    # Creators
    operators = Counter(c.operator for c in agency.creators if c.operator)
    for c in agency.creators:
        if not c.confirmed:
            out.append(Finding("warn", c.handle, "not confirmed, held off the deck"))
        if not c.terms_agreed:
            out.append(Finding("warn", c.handle, "terms not agreed yet"))
        age = _age_days(c.counted_on, today)
        if age is None:
            out.append(Finding("warn", c.handle, "follower count has no date"))
        elif age > STALE_AFTER_DAYS:
            out.append(Finding("warn", c.handle, f"follower count is {age} days old, recheck it"))
        if c.operator and operators[c.operator] > 1:
            out.append(Finding("warn", c.handle, f"shares operator '{c.operator}' with another account, held off the deck"))

    # Brands
    for b in agency.brands:
        if b.contact.lower() != "not found" and "@" in b.contact and not b.contact.startswith("@"):
            if not EMAIL.match(b.contact):
                out.append(Finding("block", b.name, f"contact '{b.contact}' is not a valid email"))
            if not b.contact_source:
                out.append(Finding("block", b.name, "email has no public source, never guess an address"))
        for h in b.creators:
            if h not in handles:
                out.append(Finding("block", b.name, f"pitch names {h}, who is not on the roster"))
            else:
                c = next(c for c in agency.creators if c.handle == h)
                shared = c.operator and operators[c.operator] > 1
                if not c.confirmed or shared:
                    out.append(Finding("block", b.name, f"pitch names {h}, who is held off the deck"))
        if b.sent and not b.approved:
            out.append(Finding("block", b.name, "marked sent but never approved"))

    return out


def summary(findings: list[Finding]) -> str:
    blocks = sum(f.level == "block" for f in findings)
    warns = sum(f.level == "warn" for f in findings)
    if not findings:
        return "All clear. Nothing blocks a pitch."
    if not blocks:
        return f"0 blocking, {warns} warnings. Clear to build the kit; review the warnings."
    return f"{blocks} blocking, {warns} warnings. Fix the blocking ones before anything goes out."
