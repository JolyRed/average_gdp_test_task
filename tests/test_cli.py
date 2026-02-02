import textwrap
from pathlib import Path

from src import cli


def write_csv(path: Path, content: str) -> None:
    path.write_text(textwrap.dedent(content).lstrip(), encoding="utf-8")


def test_cli_output(tmp_path: Path, capsys):
    p = tmp_path / "sample.csv"
    write_csv(
        p,
        """
        country,year,gdp
        A,2021,100
        B,2021,200
        """,
    )

    code = cli.main(["--files", str(p), "--report", "average-gdp"])
    captured = capsys.readouterr()
    assert code == 0
    assert "#" in captured.out
    assert "Country" in captured.out
    assert "A" in captured.out


def test_cli_missing_files(tmp_path: Path, capsys):
    code = cli.main(["--files", "missing1.csv", "missing2.csv", "--report", "average-gdp"])
    captured = capsys.readouterr()
    assert code == 4
    assert "Не найдены следующие файлы:" in captured.out
    assert "missing1.csv" in captured.out


def test_cli_unknown_report(tmp_path: Path, capsys):
    p = tmp_path / "data.csv"
    p.write_text("country,gdp\nA,100\n")
    
    code = cli.main(["--files", str(p), "--report", "unknown-report"])
    captured = capsys.readouterr()
    assert code == 2
    assert "Неизвестный отчёт:" in captured.out
