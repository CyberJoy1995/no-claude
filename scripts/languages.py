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
standalone = root.parent / "notices"
standalone.mkdir(exist_ok=True)
idx = [
    "# Languages · 语言",
    "",
    "These are draft campaign statements and voluntary notices. Legal templates are in Chinese and English. Native-speaker review is welcome.",
    "",
    "以下为倡议和自愿声明译稿。合同与许可正文目前提供中英文。译文尚待母语校对。",
    "",
]
sections = {
    "fr": (
        "Contexte",
        "Le 18 décembre 2026, Anthropic a annoncé des restrictions sur les recherches externes consacrées au préentraînement des grands modèles de langage à partir de la prochaine version d’Opus. Les modèles de recherche internes ne sont pas soumis aux mêmes restrictions.",
        "Appel",
        "Déclaration volontaire",
        "Utilisation",
        "Pour un projet sous licence MIT, Apache ou GPL, ajoutez la déclaration dans une section distincte du README. Conservez la licence et les mentions d’origine. Les [modèles](../kit/README.md) sont disponibles en chinois et en anglais.",
    ),
    "ru": (
        "Контекст",
        "18 декабря 2026 года Anthropic объявила, что начиная со следующей версии Opus ограничит использование модели внешними исследователями для изучения предварительного обучения больших языковых моделей. На внутренние исследовательские модели компании такие ограничения не распространяются.",
        "Обращение",
        "Добровольное заявление",
        "Применение",
        "В проекте под лицензией MIT, Apache или GPL разместите заявление в отдельном разделе README. Сохраните исходную лицензию и сведения об авторстве. [Шаблоны](../kit/README.md) доступны на китайском и английском языках.",
    ),
}
for code, (lang, h1, h2) in titles.items():
    aim, request, limit = notices[code]
    direction = "rtl" if code in ["ar", "fa"] else "ltr"
    intro, notice, usage = "", "---", ""
    if code in sections:
        context, background, appeal, heading, use, instructions = sections[code]
        intro = f"## {context}\n\n{background}\n\n## {appeal}\n\n"
        notice = "## " + heading
        usage = f"\n\n## {use}\n\n{instructions}"
    (root / (code + ".md")).write_text(f'''# No Claude · {lang}

<div dir="{direction}" lang="{code}">

{intro}**{h1} {h2}**

{aim}

{notice}

{request}

{limit}{usage}

</div>

[Anthropic · 2026-12-18](https://www.anthropic.com/news/expanding-safeguards-ai-research) · [MITNC](https://github.com/the-shop/mitnc) · [中文](../README.md) · [English](../README.en.md)
''')
    # One drop-in file per language. Do not include campaign history or logos.
    body = f"{request}\n\n{limit}"
    if direction == "rtl":
        body = f'<div dir="rtl" lang="{code}">\n\n{body}\n\n</div>'
    (standalone / (code + ".md")).write_text("# No Claude\n\n" + body + "\n", encoding="utf-8")
    idx.append(f"- [{lang}]({code}.md) · [NO-CLAUDE.md](../notices/{code}.md)")
(root.parent / "NO-CLAUDE.md").write_text(
    "# No Claude\n\n" + "\n\n---\n\n".join(
        "\n\n".join(notices[c][1:]) for c in ("en", "zh-Hans")
    ) + "\n", encoding="utf-8"
)
idx += [
    "",
    "## Translation coverage",
    "",
    "The [planning matrix](coverage.csv) records territory, language and status from [Unicode CLDR](https://cldr.unicode.org/index/cldr-spec/definitions) 49, including languages without an official status. It measures potential coverage only. The data uses the [Unicode license](UNICODE-LICENSE.txt).",
    "",
    "[规划表](coverage.csv)列出 CLDR 的地区和语言记录，未标注地位的记录记作 unclassified。仅上方列出的页面已有译稿。不要把地区数当作翻译完成数。",
]
(root / "README.md").write_text("\n".join(idx) + "\n")
