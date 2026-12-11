from agency import render
from agency.config import load


def test_build_writes_kit(workdir):
    agency = load(workdir / "agency.toml")
    files = render.build(agency, workdir / "out")
    names = {p.name for p in files}
    assert {"ROSTER.md", "DECK.md", "RATE_CARD.md", "REVENUE.md"} <= names
    assert len([n for n in names if n.endswith(".txt")]) == 3 * len(agency.brands)


def test_deck_has_13_slides(workdir):
    md = render.deck_md(load(workdir / "agency.toml"))
    assert md.count("\n| ") == 13 + 1


def test_reach_line_states_overlap(workdir):
    line = render.reach_line(load(workdir / "agency.toml"))
    assert "overlap not deduplicated" in line
    assert "across 14 handles" in line


def test_no_program_line(workdir):
    agency = load(workdir / "agency.toml")
    c = next(b for b in agency.brands if b.name == "Brand C")
    assert "don't run a sponsorship program" in render.outreach(agency, c, "email")


def test_dm_under_500_chars(workdir):
    agency = load(workdir / "agency.toml")
    for b in agency.brands:
        assert len(render.outreach(agency, b, "dm")) < 500
