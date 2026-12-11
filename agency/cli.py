"""agency: command line for the AI Creator Agency kit."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

from . import __version__, checks, render
from .config import load
from .revenue import SCENARIOS, Revenue, creators_needed, money, table

EXAMPLES = Path(__file__).resolve().parent / "data"


def cmd_init(args) -> int:
    dest = Path(args.dir)
    dest.mkdir(parents=True, exist_ok=True)
    for name in ("agency.example.toml", "roster.example.csv", "brands.example.csv"):
        target = dest / name.replace(".example", "")
        if target.exists() and not args.force:
            print(f"skip   {target} (exists, use --force)")
            continue
        shutil.copy(EXAMPLES / name, target)
        print(f"create {target}")
    print("\nNext: edit roster.csv and brands.csv, then run  agency check")
    return 0


def cmd_math(args) -> int:
    if args.creators:
        r = Revenue(args.creators, args.posts, args.rate, args.share)
        print(table({"yours": r}))
        print(f"\nYearly gross: {money(r.yearly_gross)}")
    else:
        print(table(SCENARIOS))
        print("\nExample rates. Pass --creators --posts --rate for your own numbers.")
    if args.target:
        n = creators_needed(args.target, args.posts, args.rate)
        print(f"\nTo gross {money(args.target)}/month at {args.posts} posts x {money(args.rate)}: {n} creators")
    return 0


def cmd_check(args) -> int:
    agency = load(args.config)
    findings = checks.run(agency)
    for f in findings:
        print(f)
    print("\n" + checks.summary(findings))
    return 1 if any(f.level == "block" for f in findings) else 0


def cmd_build(args) -> int:
    agency = load(args.config)
    findings = checks.run(agency)
    if any(f.level == "block" for f in findings) and not args.force:
        for f in findings:
            print(f)
        print("\nBlocked. Fix the items above or pass --force to build a draft anyway.")
        return 1
    for p in render.build(agency, Path(args.out)):
        print(f"write  {p}")
    print(f"\nKit ready in {args.out}/. Nothing has been sent.")
    return 0


def cmd_pitch(args) -> int:
    agency = load(args.config)
    brand = next((b for b in agency.brands if b.name.lower() == args.brand.lower()), None)
    if not brand:
        print(f"No brand named '{args.brand}' in brands.csv", file=sys.stderr)
        return 1
    print(render.outreach(agency, brand, args.kind))
    return 0


def cmd_deck(args) -> int:
    from .deck import render_deck

    agency = load(args.config)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render_deck(agency), encoding="utf-8")
    print(f"write  {out}")
    print("\nOpen it in a browser to present. Print to PDF for a file (one slide per page).")
    return 0


def cmd_status(args) -> int:
    agency = load(args.config)
    b = agency.brands
    rows = [
        ("brands prepared", len(b)),
        ("public inbox found", sum("@" in x.contact and not x.contact.startswith("@") for x in b)),
        ('"not found"', sum(x.contact.lower() == "not found" for x in b)),
        ("approved by you", sum(x.approved for x in b)),
        ("sent", sum(x.sent for x in b)),
        ("on hold", sum(not x.approved for x in b)),
    ]
    print("WAVE STATUS\n===========")
    for k, v in rows:
        print(f"{k:<22}{v}")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="agency", description="Turn a creator roster into a pitch-ready agency kit.")
    p.add_argument("--version", action="version", version=f"agency {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("init", help="copy example config, roster and brands into a folder")
    s.add_argument("dir", nargs="?", default=".")
    s.add_argument("--force", action="store_true")
    s.set_defaults(func=cmd_init)

    s = sub.add_parser("math", help="revenue math: roster x posts x rate")
    s.add_argument("--creators", type=int)
    s.add_argument("--posts", type=int, default=4)
    s.add_argument("--rate", type=float, default=1800)
    s.add_argument("--share", type=float, default=0.8, help="creator share, 0 to 1")
    s.add_argument("--target", type=float, help="monthly gross goal, prints creators needed")
    s.set_defaults(func=cmd_math)

    for name, fn, help_ in (
        ("check", cmd_check, "run guardrail checks before anything goes out"),
        ("status", cmd_status, "show the outreach wave status"),
    ):
        s = sub.add_parser(name, help=help_)
        s.add_argument("--config", default="agency.toml")
        s.set_defaults(func=fn)

    s = sub.add_parser("build", help="render roster, deck outline, rate card, revenue and outreach")
    s.add_argument("--config", default="agency.toml")
    s.add_argument("--out", default="out")
    s.add_argument("--force", action="store_true")
    s.set_defaults(func=cmd_build)

    s = sub.add_parser("deck", help="render the 13-slide pitch deck as HTML")
    s.add_argument("--config", default="agency.toml")
    s.add_argument("--out", default="out/deck.html")
    s.set_defaults(func=cmd_deck)

    s = sub.add_parser("pitch", help="print one brand's DM, email or follow-up")
    s.add_argument("brand")
    s.add_argument("--kind", choices=["dm", "email", "followup"], default="email")
    s.add_argument("--config", default="agency.toml")
    s.set_defaults(func=cmd_pitch)

    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
