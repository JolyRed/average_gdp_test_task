import textwrap
from pathlib import Path

from src.data import average_gdp_by_country


def write_csv(path: Path, content: str) -> None:
    path.write_text(textwrap.dedent(content).lstrip(), encoding="utf-8")


def test_average_single_file(tmp_path: Path):
    p = tmp_path / "a.csv"
    write_csv(
        p,
        """
        country,year,gdp
        A,2021,100
        B,2021,200
        A,2022,300
        """,
    )

    res = average_gdp_by_country([str(p)])

    assert len(res) == 2
   
    assert dict(res)["A"] == 200
    assert dict(res)["B"] == 200


def test_average_multiple_files(tmp_path: Path):
    p1 = tmp_path / "a.csv"
    p2 = tmp_path / "b.csv"
    write_csv(
        p1,
        """
        country,year,gdp
        A,2021,100
        B,2021,50
        """,
    )
    write_csv(
        p2,
        """
        country,year,gdp
        A,2022,300
        B,2022,150
        C,2022,400
        """,
    )

    res = average_gdp_by_country([str(p1), str(p2)])
    d = dict(res)
    assert round(d["A"], 6) == 200.0
    assert round(d["B"], 6) == 100.0
    assert round(d["C"], 6) == 400.0


def test_average_skip_non_numeric(tmp_path: Path):
    p = tmp_path / "a.csv"
    write_csv(
        p,
        """
        country,year,gdp
        A,2021,100
        B,2021,invalid
        A,2022,200
        """,
    )

    res = average_gdp_by_country([str(p)])
    d = dict(res)

    assert len(d) == 1
    assert d["A"] == 150.0


def test_average_skip_missing_country(tmp_path: Path):
    p = tmp_path / "a.csv"
    write_csv(
        p,
        """
        country,year,gdp
        X,2021,100
        ,2021,200
        """,
    )

    res = average_gdp_by_country([str(p)])
    d = dict(res)

    assert len(d) == 1
    assert d["X"] == 100.0


def test_average_empty_result(tmp_path: Path):
    p = tmp_path / "a.csv"
    write_csv(
        p,
        """
        country,year,gdp
        """,
    )

    res = average_gdp_by_country([str(p)])
    assert res == []
