"""Supplied. Run a .sql file on MangoLane's clean tables and print each answer.

python tools/run_sql.py 05-sql/1_choose_rows.sql
"""
from pathlib import Path
import sys

try:
    import duckdb
except ImportError:
    sys.exit("Install the packages once: python -m pip install -r tools/requirements.txt")

DATA = Path(__file__).resolve().parents[1] / "05-sql" / "supplied"


def open_tables():
    db = duckdb.connect()
    for name in ("orders", "stores", "riders"):
        path = (DATA / f"{name}.csv").as_posix().replace("'", "''")
        db.execute(f"CREATE TABLE {name} AS SELECT * FROM read_csv('{path}')")
    return db


def questions(text):
    """Split the file at each line that starts with -- Question."""
    parts, title, lines = [], "", []
    for line in text.splitlines():
        if line.strip().lower().startswith("-- question"):
            parts.append((title, lines))
            title, lines = line.strip()[3:], []
        elif not line.strip().startswith("--"):
            lines.append(line)
    parts.append((title, lines))
    return [(title, "\n".join(lines).strip()) for title, lines in parts if title or "".join(lines).strip()]


if __name__ == "__main__":
    if len(sys.argv) != 2 or not Path(sys.argv[1]).exists():
        sys.exit("Name one file, for example: python tools/run_sql.py 05-sql/1_choose_rows.sql")
    db = open_tables()
    for title, sql in questions(Path(sys.argv[1]).read_text(encoding="utf-8")):
        if title:
            print("\n" + title)
        if not sql.strip(" ;"):
            print("(no query yet)")
            continue
        try:
            print(db.execute(sql.rstrip("; \n")).fetchdf().to_string(index=False))
        except duckdb.Error as error:
            print("The database could not run this.\n" + str(error))
