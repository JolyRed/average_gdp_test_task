import textwrap
from pathlib import Path

from reports import get_report


def write_csv(path: Path, content: str) -> None:
    path.write_text(textwrap.dedent(content).lstrip(), encoding="utf-8")


def test_average_gdp_report(tmp_path: Path):
    p = tmp_path / "data.csv"
    write_csv(
        p,
        """
        country,year,gdp
        X,2021,10
        Y,2021,30
        X,2022,30
        """,
    )

    report = get_report("average-gdp")
    assert report is not None
    rows = report([str(p)])
    assert isinstance(rows, list)
    assert rows[0]["country"] == "Y"
    assert rows[0]["average_gdp"] == 30
