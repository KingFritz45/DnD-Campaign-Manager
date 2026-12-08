"""Local SQLite database; automatically initializes an empty schema."""
import sqlite3
from pathlib import Path
from contextlib import closing
import argparse

class Database:
    def __init__(self, db_path=None):
        self.db_path = Path(db_path) if db_path is not None else Path.home() / ".dnd-campaign-manager" / "campaigns.db"
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with closing(self.connect()) as connection:
            connection.executescript("BEGIN;\n" + Path(__file__).with_name("schema.sql").read_text(encoding="utf-8") + "\nCOMMIT;")

    def connect(self):
        connection = sqlite3.connect(self.db_path, timeout=5)
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def test_connection(self):
        with closing(self.connect()) as connection:
            return connection.execute("SELECT 1").fetchone()[0] == 1

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--demo", action="store_true", help="Load sample data into an unused database only")
    args = parser.parse_args()
    db = Database()
    if args.demo:
        with closing(db.connect()) as connection:
            connection.execute("BEGIN IMMEDIATE")
            if any(connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0] for table in ("Campaigns", "Players", "Characters", "Sessions")) or connection.execute("SELECT COUNT(*) FROM sqlite_sequence").fetchone()[0]:
                raise SystemExit("Demo requires a fresh, unused database.")
            # Execute within the existing transaction, without executescript's implicit commit.
            for statement in Path(__file__).with_name("sample_data.sql").read_text(encoding="utf-8").split(";"):
                if statement.strip(): connection.execute(statement)
            connection.commit()
    print(f"Database ready: {db.db_path}")
