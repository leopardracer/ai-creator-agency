from agency.cli import main


def test_math(capsys):
    assert main(["math"]) == 0
    assert "$100,800" in capsys.readouterr().out


def test_init_check_build(workdir, tmp_path, capsys):
    d = tmp_path / "mine"
    assert main(["init", str(d)]) == 0
    cfg = str(d / "agency.toml")
    assert main(["check", "--config", cfg]) == 0
    assert main(["build", "--config", cfg, "--out", str(d / "out")]) == 0
    assert "Nothing has been sent" in capsys.readouterr().out


def test_pitch_unknown_brand(workdir):
    assert main(["pitch", "Nope", "--config", str(workdir / "agency.toml")]) == 1
