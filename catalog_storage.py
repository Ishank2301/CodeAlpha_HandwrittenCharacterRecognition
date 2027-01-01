"""Versioned model catalog shared by packaging and read-only serving."""
from contextlib import closing
import sqlite3
from model_schema import validate_model


def load(path):
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro&immutable=1", uri=True)) as db:
        if db.execute("PRAGMA user_version").fetchone()[0] != 1:
            raise ValueError("Unsupported catalog version")
        biases = db.execute("SELECT id,bias FROM model ORDER BY id").fetchall()
        if [idx for idx, _ in biases] != list(range(10)):
            raise ValueError("Invalid class index")
        rows = [[] for _ in biases]
        for label, col, value in db.execute(
                "SELECT class_id,feature,coefficient FROM weights ORDER BY class_id,feature"):
            if not 0 <= label < 10 or col != len(rows[label]):
                raise ValueError("Non-contiguous coefficients")
            rows[label].append(value)
        data = {"weights": rows, "bias": [value for _, value in biases]}
        validate_model(data)
        return data


def build(path, data):
    validate_model(data)
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("PRAGMA user_version=1")
        db.execute("CREATE TABLE model (id INTEGER PRIMARY KEY, bias REAL NOT NULL)")
        db.executemany("INSERT INTO model VALUES (?,?)", enumerate(data["bias"]))
        db.execute("""CREATE TABLE weights(class_id INTEGER, feature INTEGER,
                       coefficient REAL NOT NULL, PRIMARY KEY(class_id,feature))""")
        db.executemany("INSERT INTO weights VALUES (?,?,?)",
                       ((i,j,x) for i,row in enumerate(data["weights"]) for j,x in enumerate(row)))
    if load(path)["weights"] != data["weights"]:
        raise ValueError("Catalog failed verification")
