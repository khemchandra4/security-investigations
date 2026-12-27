"""Check the portfolio detection against synthetic VPC flow records."""
import sqlite3
from pathlib import Path


def main():
    db = sqlite3.connect(":memory:")
    db.execute("""
        CREATE TABLE vpc_flow_logs (
            srcaddr TEXT, dstaddr TEXT, dstport INTEGER, action TEXT,
            year TEXT, month TEXT, day TEXT, start_time INTEGER, end_time INTEGER
        )
    """)

    def add(source, ports, action="REJECT", day="13", destination="192.0.2.20"):
        start = 1786579200 if day == "13" else 1786665600
        rows = (
            (source, destination, port, action, "2026", "08", day, start+i, start+i+1)
            for i, port in enumerate(ports)
        )
        db.executemany("INSERT INTO vpc_flow_logs VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", rows)

    add("192.0.2.1", [*range(1, 17), 16])
    add("192.0.2.2", range(1, 16))
    add("192.0.2.2", [16], action="ACCEPT")
    add("192.0.2.2", [16], day="14")
    add("192.0.2.2", [16], destination="192.0.2.21")
    add("192.0.2.3", [22] * 40)

    query = Path(__file__).with_name("rejected_ports.sql").read_text(encoding="utf-8")
    matches = db.execute(query).fetchall()
    db.close()
    expected = [("192.0.2.1", "192.0.2.20", 16, 17, 1786579200, 1786579217)]
    if matches != expected:
        raise SystemExit(f"Unexpected detection result: {matches!r}")
    print("PASS: 192.0.2.1 to 192.0.2.20 matched with 16 distinct ports and 17 rejected records.")


if __name__ == "__main__":
    main()
