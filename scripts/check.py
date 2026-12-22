"""Offline validation. Checks generated text, local links and command behavior."""

import json
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

from export import base, export
from robots import merge


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def cli(script, *args, ok=True):
    r = subprocess.run(
        [sys.executable, str(base / "scripts" / script), *args],
        capture_output=True,
        check=False,
        text=True,
    )
    check((r.returncode == 0) == ok, (script, args, r.stderr))
    return r.stdout


cli("bundle_skill.py", "--check")
print(cli("check_adoption.py").strip())
docs = json.loads((base / "kit/index.json").read_text(encoding="utf-8"))["documents"]
check(len(docs) == len({d["id"] for d in docs}) == 40, "catalogue IDs")
check(
    {d["path"] for d in docs}
    == {p.relative_to(base).as_posix() for p in (base / "kit").glob("*/*.md")},
    "stale catalogue",
)
fields = {
    "holder": "Example",
    "scope": "test version",
    "date": "2027-01-01",
    "contact": "example@example.org",
    "agreement": "Example order 45",
}
for row in docs:
    for lang in ["zh", "en", "both"]:
        out = export(row["id"], lang, fields)
        check(
            len(out) > 60
            and not re.search(r"\[(holder|scope|date|contact|agreement)\]", out),
            row,
        )
        if row["group"] in ["services", "assets"]:
            check(
                "Claude Code" in out
                and "Example" in out
                and len(re.findall(r"\*\*\d", out)) == (12 if lang == "both" else 6),
                row,
            )
        if row["group"] == "licenses":
            check("Anthropic" in out and "Claude" in out, row)
        if row["id"] == "rsl":
            ET.fromstring(re.search(r"<rsl .*?</rsl>", out, re.DOTALL)[0])
for path in base.rglob("*.md"):
    if ".git" in path.parts:
        continue
    content = path.read_text(encoding="utf-8")
    for relative in re.findall(r"\]\(([^)\s]+)\)", content):
        if relative.startswith(("https://", "http://", "#")):
            continue
        check((path.parent / relative.split("#")[0]).exists(), (path, relative))
    check(content.count("```") % 2 == 0, path)
locales = json.loads((base / "translations/statement.json").read_text(encoding="utf-8"))
single = base / "notices"
check({p.stem for p in single.glob("*.md")} == set(locales), "standalone languages")
bilingual = (base / "NO-CLAUDE.md").read_text(encoding="utf-8")
for row in (base / "translations/notices.tsv").read_text(encoding="utf-8").splitlines():
    code, _, request, limit = row.split("\t")
    content = (single / f"{code}.md").read_text(encoding="utf-8")
    check(request in content and limit in content, code)
    if code in ("en", "zh-Hans"):
        check(request in bilingual and limit in bilingual, "bilingual notice")
ET.parse(base / "badge.svg")
for filename in ["README.md", "README.en.md"]:
    page = (base / filename).read_text(encoding="utf-8")
    if "<details>" in page:
        top, extra = page.split("<details>", 1)
        menu = top + extra.split("</details>", 1)[0]
    else:
        top = menu = page
    for code in locales:
        url = {"zh-Hans": "README.md", "en": "README.en.md"}.get(code)
        if not url or url == filename:
            url = f"translations/{code}.md"
        check(menu.count(f"]({url})") == 1, (filename, code))
        if code in {"zh-Hans", "en", "fr", "ru"}:
            check(f"]({url})" in top, (filename, code))
for code in locales:
    check(
        "Anthropic"
        in (base / "translations" / (code + ".md")).read_text(encoding="utf-8"),
        code,
    )
check(
    merge("", "background")
    == (base / "kit/web/robots.txt").read_text(encoding="utf-8"),
    "robots mismatch",
)
for mode in ["training", "search", "background"]:
    config = merge("User-agent: *\nDisallow: /private/", mode)
    check(
        "/private/" in config
        and "Claude-User" not in config
        and "Claude-Agent" not in config,
        mode,
    )
    try:
        merge(config.lower(), mode)
    except ValueError:
        pass
    else:
        raise ValueError("existing group accepted")
cli("export.py", "api", ok=False)
cli("export.py", "unknown", ok=False)
cli("proposal.py", "--project", "example/test", "--notice", "mit")
cli("proposal.py", "--project", "example/*", "--notice", "mit", ok=False)
cli("proposal.py", "--project", "example/test", "--notice", "source", ok=False)
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "draft.md"
    cli("export.py", "mit", "--out", str(path))
    before = path.read_bytes()
    cli("export.py", "bsd-2", "--out", str(path), ok=False)
    check(before == path.read_bytes(), "overwrite")
print(
    f"OK · {len(docs) * 3} exports · {len(locales)} locales · links, robots, XML, CLI guards"
)
