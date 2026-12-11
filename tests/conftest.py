import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture
def workdir(tmp_path):
    for name in ("agency.example.toml", "roster.example.csv", "brands.example.csv"):
        shutil.copy(ROOT / "agency" / "data" / name, tmp_path / name.replace(".example", ""))
    return tmp_path
