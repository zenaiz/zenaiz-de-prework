"""Check the four answers in 4_try_questions.sql. It also adds a few new orders, then checks again."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from run_sql import duckdb, open_tables, questions

text = (Path(__file__).parent / "4_try_questions.sql").read_text(encoding="utf-8")
mine = {title.split()[1]: sql for title, sql in questions(text) if title}
MONDAY = "order_date = '2027-01-04' AND status = 'delivered'"
right = {
    "1": f"SELECT count(*) FROM orders WHERE {MONDAY}",
    "2": f"SELECT order_id FROM orders WHERE {MONDAY} AND minutes > 15 ORDER BY order_id",
    "3": "SELECT store_name, count(*) c FROM orders JOIN stores USING (store_id) WHERE status = 'delivered' GROUP BY 1 ORDER BY c DESC",
    "4": "SELECT order_date, sum(amount) FROM orders WHERE status = 'delivered' GROUP BY 1 ORDER BY 1",
}
tips = {
    "1": "Use COUNT(*) with two conditions in WHERE: the date and the status.",
    "2": "Late means minutes > 15. An order that took exactly 15 minutes is on time.",
    "3": "Join stores for the name. Leave out the date, because this is the whole week.",
    "4": "Use SUM(amount), GROUP BY order_date and only delivered orders.",
}
NEW = """INSERT INTO orders VALUES
 ('M901', '2027-01-04', '2027-01-04 21:00:00', 'S3', 'D1', 'delivered', 15, 100),
 ('M902', '2027-01-04', '2027-01-04 21:05:00', 'S3', 'D1', 'delivered', 40, 100),
 ('M903', '2027-01-04', '2027-01-04 21:10:00', 'S2', 'D1', 'cancelled', 30, 100),
 ('M904', '2027-01-11', '2027-01-11 09:00:00', 'S1', 'D2', 'delivered', 9, 500)"""


def rows(db, sql):
    return [tuple(str(int(x)) if isinstance(x, (int, float)) or type(x).__name__ == "Decimal" else str(x) for x in row)
            for row in db.execute(sql.rstrip("; \n")).fetchall()]


today, later = open_tables(), open_tables()
later.execute(NEW)
passed = 0
for number, answer in right.items():
    sql = mine.get(number, "")
    if not sql.strip(" ;"):
        print("FIX   Question", number, "- write a query, end it with a semicolon and save.")
        continue
    try:
        got, got_later = rows(today, sql), rows(later, sql)
    except duckdb.Error as error:
        print("FIX   Question", number, "-", str(error).splitlines()[0])
        continue
    want, want_later = rows(today, answer), rows(later, answer)
    if got == want and got_later == want_later:
        print("PASS  Question", number)
        passed += 1
    elif sorted(got) == sorted(want) and sorted(got_later) == sorted(want_later):
        print("FIX   Question", number, "- the right rows in a different order. Check ORDER BY.")
    elif got == want:
        print("FIX   Question", number, "- right today, wrong when new orders arrive.", tips[number])
    else:
        print("FIX   Question", number, "-", tips[number])
print(f"{passed}/4 questions passed")
sys.exit(0 if passed == 4 else 1)
