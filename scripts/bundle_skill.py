"""Build a standalone, offline reference from the bilingual source templates."""

import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
dest = root / "skills/no-claude-proposal/references/catalog.json"


def bundle():
    kit = json.loads((root / "kit/index.json").read_text(encoding="utf-8"))
    for doc in kit["documents"]:
        if doc["group"] == "licenses":
            text = (root / doc["path"]).read_text(encoding="utf-8")
            zh, en = text.split("## 中文文本\n\n", 1)[1].split(
                "\n## English text\n\n", 1
            )
            doc["notice"] = {
                "zh": zh.strip(),
                "en": en.split("\n## 参考资料", 1)[0].strip(),
            }
    return json.dumps(kit, ensure_ascii=False, indent=2) + "\n"


if __name__ == "__main__":
    if "--check" in sys.argv:
        if dest.read_text(encoding="utf-8") != bundle():
            raise SystemExit("Skill catalogue needs regeneration")
    else:
        dest.write_text(bundle(), encoding="utf-8")
