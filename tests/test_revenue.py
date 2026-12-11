import pytest

from agency.revenue import SCENARIOS, Revenue, creators_needed, money


def test_full_roster_is_100k():
    r = SCENARIOS["full"]
    assert r.gross == 100_800
    assert r.creator_payout == pytest.approx(80_640)
    assert r.margin == pytest.approx(20_160)


def test_scenarios_scale_up():
    g = [SCENARIOS[k].gross for k in ("starter", "growth", "full")]
    assert g == sorted(g)


def test_yearly():
    assert Revenue(10, 3, 1200, 0.8).yearly_gross == 432_000


def test_creators_needed_rounds_up():
    assert creators_needed(100_000, 4, 1800) == 14
    assert creators_needed(7_201, 4, 1800) == 2


def test_creators_needed_rejects_zero():
    with pytest.raises(ValueError):
        creators_needed(1000, 0, 1800)


def test_money():
    assert money(100800) == "$100,800"
