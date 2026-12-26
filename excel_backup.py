"""Excel backup and restore of all competition data."""
import os
from contextlib import closing

import pandas as pd

import database
from paths import DATA_DIR

BACKUP_PATH = os.path.join(DATA_DIR, "backup.xlsx")
TABLES = {
    "age_categories": ("id", "name", "weight"),
    "athletes": ("id", "category_id") + database.ATHLETE_FIELDS,
}


def backup(path=BACKUP_PATH):
    with closing(database.connect()) as conn, pd.ExcelWriter(path, engine="openpyxl") as writer:
        for table, columns in TABLES.items():
            df = pd.read_sql(f"SELECT {', '.join(columns)} FROM {table}", conn)
            df.to_excel(writer, sheet_name=table, index=False)


def restore(path=BACKUP_PATH):
    """Load a backup. Old single-sheet backups restore categories only."""
    sheets = pd.read_excel(path, sheet_name=None, dtype=str, keep_default_na=False)
    if "age_categories" not in sheets:
        first = next(iter(sheets.values()))
        sheets = {"age_categories": first}

    # Validate everything before touching the database.
    data = {}
    for table, columns in TABLES.items():
        if table not in sheets:
            continue
        df = sheets[table]
        if not set(columns) <= set(df.columns):
            raise ValueError(f"Invalid backup: missing columns in '{table}'")
        data[table] = list(df[list(columns)].itertuples(index=False, name=None))

    with closing(database.connect()) as conn, conn:  # one transaction
        for table, rows in data.items():
            columns = TABLES[table]
            marks = ", ".join("?" * len(columns))
            conn.execute(f"DELETE FROM {table}")
            conn.executemany(
                f"INSERT INTO {table} ({', '.join(columns)}) VALUES ({marks})", rows
            )
