"""Check identical input contracts on both SQLite deployments."""
import importlib.util
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent


class ContractTests(unittest.TestCase):
    def test_services(self):
        with tempfile.TemporaryDirectory() as tmp:
            from unittest.mock import patch
            out = Path(tmp) / "release"
            subprocess.run([sys.executable, "prepare_release.py", str(out)], cwd=ROOT, check=True)
            with patch.dict(os.environ, APP_DB=str(Path(tmp) / "test.db")):
                for path in (ROOT / "service.py", out / "main.py"):
                    with self.subTest(target=path.name):
                        spec = importlib.util.spec_from_file_location("contract", path)
                        module = importlib.util.module_from_spec(spec)
                        spec.loader.exec_module(module)
                        with TestClient(module.app) as client:
                            self.check_api(client)

    def check_api(self, client):
        def post(payload):
            return client.post("/api/predict", json=payload)

        import json
        samples = json.loads((ROOT / "digit_fixtures.json").read_text())
        sample = json.loads((ROOT / "web/model.json").read_text())["sample"]
        self.assertEqual(post({"features": sample}).json()["label"], 7)
        for label, values in enumerate(samples):
            self.assertEqual(post({"features": values}).json()["label"], label)
        for bad in ([0]*64, [1]*63, [1]*65, [1.01]*64, [-1]*64, ["1"]*64, [True]*64):
            self.assertEqual(post({"features": bad}).status_code, 422)

    def test_model(self):
        from model_schema import validate_model
        for data in (
            {"weights": [[0]*63]*10, "bias": [0]*10},
            {"weights": [[0]*64]*9, "bias": [0]*10},
            {"weights": [[math.inf]*64]*10, "bias": [0]*10},
            {"weights": [[0]*64]*10, "bias": [math.nan]*10},
        ):
            with self.assertRaises(ValueError):
                validate_model(data)
