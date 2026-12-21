"""Usage: python3 scripts/locales.py /path/to/node_modules/cldr-core (49.0.0)."""

import csv
import json
import shutil
import sys
from pathlib import Path

src = Path(sys.argv[1])
dst = Path(__file__).resolve().parents[1] / "translations"
data = json.loads(
    (src / "supplemental/territoryInfo.json").read_text(encoding="utf-8")
)["supplemental"]
assert data["version"]["_cldrVersion"] == "49"
shutil.copyfile(src / "LICENSE", dst / "UNICODE-LICENSE.txt")
with (dst / "coverage.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["territory", "language", "CLDR_status"])
    for region, info in sorted(data["territoryInfo"].items()):
        for lang, row in sorted(info.get("languagePopulation", {}).items()):
            w.writerow(
                [
                    region,
                    lang.replace("_", "-"),
                    row.get("_officialStatus", "unclassified"),
                ]
            )
