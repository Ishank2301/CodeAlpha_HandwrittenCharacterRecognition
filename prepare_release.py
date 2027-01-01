import json
from pathlib import Path
import shutil
import sys
from catalog_storage import build


src = Path(__file__).resolve().parent
out = Path(sys.argv[1]).resolve()
model = json.loads((src / "web/model.json").read_text(encoding="utf8"))
out.mkdir(exist_ok=False, parents=True)
build(out / "catalog.db", model)
for source, target in [
    ("service.py", "main.py"),
    ("requirements-api.txt", "requirements.txt"),
    ("catalog_storage.py", "catalog_storage.py"),
    ("model_schema.py", "model_schema.py"),
]:
    shutil.copyfile(src / source, out / target)
(out / "client").mkdir()
for asset in ["index.html", "app.js"]:
    shutil.copyfile(src / "client" / asset, out / "client" / asset)
page = out / "client/index.html"
page.write_text(page.read_text(encoding="utf8").replace(
    "SQLite stores daily totals for up to 31 days. It does not store individual requests or responses.",
    "The server reads an indexed model database. It saves no inputs or predictions."), encoding="utf8")
(out / ".python-version").write_text("3.12")
(out / "vercel.json").write_text(json.dumps({"framework":"fastapi","functions":{"main.py":{"includeFiles":"{catalog.db,client/**}"}}}))
