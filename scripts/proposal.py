"""Print a nonbinding draft for one named project. No remote access."""

import argparse
import json
import re

from export import base, export

p = argparse.ArgumentParser(description=__doc__)
ids = [
    d["id"]
    for d in json.loads((base / "kit/index.json").read_text(encoding="utf-8"))[
        "documents"
    ]
    if d["group"] == "licenses"
]
p.add_argument("--project", required=True)
p.add_argument("--notice", required=True, choices=ids)
p.add_argument("--lang", choices=["zh", "en"], default="en")
args = p.parse_args()
if not re.fullmatch(
    r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9_.-]{1,100}", args.project
) or args.project.split("/")[1] in {".", ".."}:
    p.error("Expected one OWNER/REPO")
print("# " + args.project)
if args.lang == "zh":
    print(
        "本地讨论稿。维护者邀请、许可及重复提案均待人工核实。\n\n建议仅在项目文档中说明对 Anthropic 再利用作品的意愿。保留所有许可文件和现有权利。本稿使用 No Claude Project 模板生成。\n"
    )
else:
    print(
        "Local draft. Verify the invitation, license and prior discussions first.\n\nProposed documentation-only notice on reuse by Anthropic. Keep all licenses and rights unchanged. Generated with a No Claude Project template.\n"
    )
print(export(args.notice, args.lang, {}))
