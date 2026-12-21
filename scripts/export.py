"""Export a single draft from the local catalogue. Never modifies the target project."""

import argparse
import json
import re
from pathlib import Path

base = Path(__file__).resolve().parents[1]


def export(key, lang, fields):
    rows = json.loads((base / "kit/index.json").read_text(encoding="utf-8"))[
        "documents"
    ]
    row = next((d for d in rows if d["id"] == key), None)
    if not row:
        raise ValueError("Unknown ID. See kit/index.json")
    body = (base / row["path"]).read_text(encoding="utf-8")
    if lang != "both":
        split = body.split("## 中文文本\n\n")[1].split("\n## English text\n\n")
        body = (
            split[0]
            if lang == "zh"
            else split[1].split("\n## 配置示例")[0].split("\n## 参考资料")[0]
        )
        if "## 配置示例" in split[1]:
            body += (
                "\n\n"
                + split[1]
                .split("## 配置示例")[1]
                .split("\n## 参考资料")[0]
                .split("\n", 1)[1]
            )
        body = (
            "# " + row["name" if lang == "zh" else "en"] + " · 0.1 · Draft\n\n" + body
        )

    def replace(m):
        val = fields.get(m[1], "").strip()
        if not val or any(c in val for c in "\r\n[]<>"):
            raise ValueError("Provide a plain value for --" + m[1])
        return val

    return re.sub(r"\[(holder|scope|contact|date|agreement)\]", replace, body)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("key", nargs="?")
    p.add_argument("--list", action="store_true")
    p.add_argument("--lang", choices=["en", "zh", "both"], default="both")
    for k in ["holder", "scope", "date", "contact", "agreement"]:
        p.add_argument("--" + k)
    p.add_argument("--out", type=Path)
    args = p.parse_args()
    if args.list:
        for row in json.loads((base / "kit/index.json").read_text(encoding="utf-8"))[
            "documents"
        ]:
            print(row["id"], row["name"], row["en"], sep="\t")
        raise SystemExit
    if not args.key:
        p.error("Document ID required. See --list")
    try:
        result = export(args.key, args.lang, {k: v for k, v in vars(args).items() if v})
        if args.out:
            with args.out.open("x", encoding="utf-8") as f:
                f.write(result)
        else:
            print(result)
    except (FileExistsError, ValueError) as e:
        p.error(str(e))
