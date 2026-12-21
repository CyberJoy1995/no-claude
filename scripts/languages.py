"""Render localized notices from UTF-8 content. No network requests."""

import json
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "translations"
titles = json.loads((root / "statement.json").read_text(encoding="utf-8"))
notices = {}
for line in (root / "notices.tsv").read_text(encoding="utf-8").splitlines():
    key, aim, request, limit = line.split("\t")
    if key in notices:
        raise ValueError(key)
    notices[key] = (aim, request, limit)
if set(titles) != set(notices):
    raise ValueError("Locale set mismatch")
idx = [
    "# Languages · 语言",
    "",
    "These are draft campaign statements and voluntary notices. Legal templates are in Chinese and English. Native-speaker review is welcome.",
    "",
    "以下为倡议和自愿声明译稿。合同与许可正文目前提供中英文。译文尚待母语校对。",
    "",
]
for code, (lang, h1, h2) in titles.items():
    aim, request, limit = notices[code]
    direction = "rtl" if code in ["ar", "fa"] else "ltr"
    (root / (code + ".md")).write_text(f'''# No Claude Project · {lang}

<div dir="{direction}" lang="{code}">

**{h1} {h2}**

{aim}

---

{request}

{limit}

</div>

[Anthropic · 2026-12-18](https://www.anthropic.com/news/expanding-safeguards-ai-research) · [MITNC](https://github.com/the-shop/mitnc) · [中文](../README.md) · [English](../README.en.md)
''')
    idx.append(f"- [{lang}]({code}.md)")
idx += [
    "",
    "## Translation coverage",
    "",
    "The [planning matrix](coverage.csv) records territory, language and status from [Unicode CLDR](https://cldr.unicode.org/index/cldr-spec/definitions) 49, including languages without an official status. It measures potential coverage only. The data uses the [Unicode license](UNICODE-LICENSE.txt).",
    "",
    "[规划表](coverage.csv)列出 CLDR 的地区和语言记录，未标注地位的记录记作 unclassified。仅上方列出的页面已有译稿。不要把地区数当作翻译完成数。",
]
(root / "README.md").write_text("\n".join(idx) + "\n")
