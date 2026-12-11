from datetime import date

from agency import checks
from agency.config import load


def findings(workdir):
    return checks.run(load(workdir / "agency.toml"), today=date(2026, 12, 11))


def test_example_has_no_blocks(workdir):
    assert not [f for f in findings(workdir) if f.level == "block"]


def test_shared_operator_is_held(workdir):
    msgs = [str(f) for f in findings(workdir)]
    assert any("@creator15" in m and "operator" in m for m in msgs)


def test_pitching_a_held_creator_blocks(workdir):
    p = workdir / "brands.csv"
    p.write_text(p.read_text().replace("@creator01;@creator02;@creator03", "@creator15;@creator02;@creator03", 1))
    assert any(f.level == "block" and "@creator15" in f.message for f in findings(workdir))


def test_guessed_email_blocks(workdir):
    p = workdir / "brands.csv"
    p.write_text(p.read_text().replace("brand-a.example/partners", "", 1))
    assert any(f.level == "block" and "never guess" in f.message for f in findings(workdir))


def test_sent_without_approval_blocks(workdir):
    p = workdir / "brands.csv"
    lines = p.read_text().splitlines()
    lines[3] = lines[3].rsplit(",", 2)[0] + ",no,yes"
    p.write_text("\n".join(lines) + "\n")
    assert any("never approved" in f.message for f in findings(workdir))


def test_stale_followers_warn(workdir):
    out = checks.run(load(workdir / "agency.toml"), today=date(2027, 2, 1))
    assert any("days old" in f.message for f in out)
