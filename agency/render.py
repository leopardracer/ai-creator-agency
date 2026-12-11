"""Render the kit: roster, reach line, rate card, deck outline and outreach."""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from string import Template

from .config import Agency, Brand
from .revenue import Revenue, money

TEMPLATES = Path(__file__).resolve().parent / "templates"

DECK = [
    ("Cover", "{name}, {positioning}"),
    ("Positioning", "Who {name} is for: {niche}"),
    ("The brand's problem", "Booking creators one by one is slow and inconsistent"),
    ("Roster", "{count} creators, grouped by what they make"),
    ("Creator fit before follower count", "Why the right voice beats the biggest number"),
    ("Reach", "{reach}"),
    ("Examples", "Real past posts that show each group's style"),
    ("The pilot", "One product, a few creators, one call to action"),
    ("Process", "Confirm, create, approve, report"),
    ("Measurement", "Attention, traffic, activation, reported separately"),
    ("Boundaries", "Native labels, real claims, no bought engagement"),
    ("Scope and packages", "{packages}"),
    ("Next step", "Book a pilot call"),
]


def confirmed(agency: Agency):
    return [c for c in agency.creators if c.confirmed and not _shared_operator(agency, c.operator)]


def _shared_operator(agency: Agency, operator: str) -> bool:
    return bool(operator) and sum(c.operator == operator for c in agency.creators) > 1


def reach_line(agency: Agency) -> str:
    on_deck = confirmed(agency)
    total = sum(c.followers for c in on_deck)
    dates = sorted({c.counted_on for c in on_deck if c.counted_on})
    when = dates[-1] if dates else "undated"
    if total >= 1_000_000:
        k = f"~{total / 1_000_000:.1f}M"
    elif total >= 1000:
        k = f"~{total / 1000:,.0f}K"
    else:
        k = str(total)
    return (
        f"{k} gross followers across {len(on_deck)} handles, overlap not deduplicated. "
        f"Public follower counts, {when}; audiences may overlap. "
        "Gross followers are not campaign impressions."
    )


def roster_md(agency: Agency) -> str:
    groups: dict[str, list] = defaultdict(list)
    for c in confirmed(agency):
        groups[c.group].append(c)
    lines = ["| Group | Creators | On the roster |", "|---|---|---:|"]
    for g, cs in groups.items():
        lines.append(f"| {g} | {', '.join(c.handle for c in cs)} | {len(cs)} |")
    held = len(agency.creators) - len(confirmed(agency))
    lines += [
        "",
        "```",
        "ROSTER CHECK",
        "============",
        f"Handles given:   {len(agency.creators):>4}",
        f"Held back:       {held:>4}",
        f"On the deck:     {len(confirmed(agency)):>4}",
        "```",
    ]
    return "\n".join(lines)


def rate_card_md(agency: Agency) -> str:
    lines = [f"# {agency.name} rate card", "", "| Package | Creators | What's included | Price |", "|---|---:|---|---:|"]
    for p in agency.packages:
        lines.append(f"| {p.name} | {p.creators} | {p.includes} | {p.price} |")
    return "\n".join(lines)


def deck_md(agency: Agency) -> str:
    ctx = {
        "name": agency.name,
        "positioning": agency.positioning,
        "niche": agency.niche,
        "count": len(confirmed(agency)),
        "reach": reach_line(agency),
        "packages": ", ".join(p.name for p in agency.packages) or "Pilot, Launch, Monthly",
    }
    lines = [f"# {agency.name}: 13-slide deck outline", "", "| # | Slide | On it |", "|---:|---|---|"]
    for i, (title, body) in enumerate(DECK, 1):
        lines.append(f"| {i} | {title} | {body.format(**ctx)} |")
    return "\n".join(lines)


def revenue_md(agency: Agency) -> str:
    r = Revenue(len(confirmed(agency)), agency.posts_per_creator, agency.rate_per_post, agency.creator_share)
    return "\n".join([
        f"# {agency.name} revenue math",
        "",
        "| Line | Value |",
        "|---|---:|",
        f"| Creators on the deck | {r.creators} |",
        f"| Posts per creator per month | {r.posts_per_creator} |",
        f"| Rate per post | {money(r.rate_per_post)} |",
        f"| **Gross per month** | **{money(r.gross)}** |",
        f"| Creator payout ({r.creator_share:.0%}) | {money(r.creator_payout)} |",
        f"| **Your margin per month** | **{money(r.margin)}** |",
        f"| Gross per year | {money(r.yearly_gross)} |",
        "",
        "Your inputs, not a promise of income.",
    ])


def outreach(agency: Agency, brand: Brand, kind: str) -> str:
    tpl = Template((TEMPLATES / f"{kind}.txt").read_text(encoding="utf-8"))
    names = brand.creators or ["@creator"]
    creators = ", ".join(names[:-1]) + (" and " if len(names) > 1 else "") + names[-1]
    no_program = (
        "\nI know you don't run a sponsorship program, so this is a one-off creator pilot inquiry.\n"
        if not brand.has_sponsorship_program
        else ""
    )
    return tpl.safe_substitute(
        brand=brand.name,
        operator=agency.operator,
        agency=agency.name,
        niche=agency.niche,
        creators=creators,
        outcome=brand.outcome,
        to=brand.contact,
        no_program=no_program,
    )


def build(agency: Agency, out: Path) -> list[Path]:
    out.mkdir(parents=True, exist_ok=True)
    files = {
        "ROSTER.md": roster_md(agency),
        "RATE_CARD.md": rate_card_md(agency),
        "DECK.md": deck_md(agency),
        "REVENUE.md": revenue_md(agency),
    }
    from .deck import render_deck

    files["deck.html"] = render_deck(agency).rstrip("\n")
    written = []
    for name, body in files.items():
        p = out / name
        p.write_text(body + "\n", encoding="utf-8")
        written.append(p)
    pitches = out / "outreach"
    pitches.mkdir(exist_ok=True)
    for b in agency.brands:
        slug = "".join(ch.lower() if ch.isalnum() else "-" for ch in b.name).strip("-")
        for kind in ("dm", "email", "followup"):
            p = pitches / f"{slug}.{kind}.txt"
            p.write_text(outreach(agency, b, kind), encoding="utf-8")
            written.append(p)
    return written
