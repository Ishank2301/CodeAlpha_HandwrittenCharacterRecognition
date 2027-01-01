import sqlite3
import unittest
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from catalog_storage import build, load


class TestStorage(unittest.TestCase):
    def test_schema(self):
        model = {"weights": [[1]*64 for _ in range(10)], "bias": [0]*10}
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "catalog.db"
            build(path, model)
            self.assertEqual(load(path), model)
            with closing(sqlite3.connect(path)) as db, db:
                db.execute("DELETE FROM weights WHERE feature=5")
            with self.assertRaises(ValueError):
                load(path)
            with closing(sqlite3.connect(path)) as db:
                db.execute("PRAGMA user_version=2")
            with self.assertRaisesRegex(ValueError, "Unsupported"):
                load(path)
