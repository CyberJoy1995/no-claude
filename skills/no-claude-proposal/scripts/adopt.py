"""Offline No Claude notice planner. Read-only unless --write ID is requested."""

import argparse
import json
import re
import sys
from pathlib import Path

catalog = json.loads(
    (Path(__file__).resolve().parents[1] / "references/catalog.json").read_text(
        encoding="utf-8"
    )
)
docs = {d["id"]: d for d in catalog["documents"]}
notices = [k for k, v in docs.items() if "notice" in v]
codes = {
    "MIT": "mit",
    "BSD-2-Clause": "bsd-2",
    "BSD-3-Clause": "bsd-3",
    "Apache-2.0": "apache-2",
    "MPL-2.0": "mpl-2",
    "CC0-1.0": "cc0",
    "ODbL-1.0": "odbl",
    "ODC-By-1.0": "odc-by",
}
for key in notices:
    if key.startswith("cc-"):
        codes[key.upper() + "-4.0"] = key
    if key.endswith("gpl-3"):
        for suffix in ("-only", "-or-later", ""):
            codes[key.upper() + ".0" + suffix] = key
filename = "NO-CLAUDE.md"
license_name = re.compile(r"(?:licen[sc]e|copying)(?:[._-].+)?", re.IGNORECASE)


def read(path):
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 524288:
        raise ValueError("unreadable_or_oversize")
    return path.read_text(encoding="utf-8-sig")


def identify(body):
    line = " ".join(body.strip().lower().split())
    if "no claude" in line or "excluded party" in line:
        return ""
    found = re.findall(
        r"(?im)^\s*(?:[#*/-]+\s*)?SPDX-License-Identifier:[ \t]*([^\r\n]+)", body
    )
    if found:
        return found[0].strip() if len(set(found)) == 1 else ""
    if (
        line.startswith("mit license")
        and "permission is hereby granted, free of charge" in line
        and "the software is provided" in line
    ):
        return "MIT"
    if (
        line.startswith("apache license version 2.0")
        and "terms and conditions for use, reproduction, and distribution" in line
    ):
        return "Apache-2.0"
    if line.startswith("mozilla public license version 2.0"):
        return "MPL-2.0"
    for title, code in (
        ("gnu general public license", "GPL"),
        ("gnu affero general public license", "AGPL"),
        ("gnu lesser general public license", "LGPL"),
    ):
        if line.startswith(title + " version 3,"):
            return code + "-3.0"
    for n in (2, 3):
        if (
            line.startswith((f"bsd {n}-clause", f"bsd-{n}-clause"))
            and "redistribution and use" in line
        ):
            return f"BSD-{n}-Clause"
    return ""


def inspect(root):
    seen = {}
    issues = []
    for path in sorted(root.iterdir(), key=lambda x: x.name.lower()):
        name = path.name
        if name.lower() == "licenses":
            issues.append("multiple_scopes")
        if name.lower() in {"readme.md", "readme.rst", "readme", "readme.txt"}:
            try:
                if re.search(
                    r"(?i)no[- ]claude|voluntary request concerning this|关于本项目的自愿请求|关于本作品的自愿请求",
                    read(path),
                ):
                    issues.append("review_existing_mention")
            except (OSError, ValueError):
                issues.append("unreadable_readme")
        if name not in {
            "package.json",
            "Cargo.toml",
            "pyproject.toml",
        } and not license_name.fullmatch(name):
            continue
        try:
            data = read(path)
            if license_name.fullmatch(name):
                code = identify(data)
            elif name == "package.json":
                code = json.loads(data).get("license")
                if code is None:
                    continue
            else:
                section = "project" if name == "pyproject.toml" else "package"
                block = re.search(
                    r"(?ms)^\[" + section + r"\]\s*$(.*?)(?=^\[|\Z)", data
                )
                if not block:
                    continue
                field = re.search(r"(?m)^license\s*=\s*([^\n]+)", block[1])
                if not field:
                    continue
                val = re.fullmatch(r"""["']([^"']+)["']\s*(?:#.*)?""", field[1])
                code = val[1] if val else ""
            seen[name] = code if isinstance(code, str) and code in codes else None
        except (OSError, ValueError, AttributeError):
            seen[name] = None
    ids = set(seen.values())
    if not ids:
        issues.append("no_license_signal")
    if None in ids:
        issues.append("unknown_or_compound_license")
    if len(ids) > 1:
        issues.append("conflicting_signals")
    if not any(license_name.fullmatch(k) for k in seen):
        issues.append("missing_license_file")
    return seen, issues


def run(args):
    root = args.project.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("project_directory_required")
    evidence, issues = inspect(root)
    result = {
        "schema": 1,
        "catalog": catalog["version"],
        "status": "review",
        "evidence": evidence,
        "issues": issues,
        "changes": [],
    }
    if args.goal != "notice":
        result.update(
            template=args.goal,
            source=docs[args.goal]["path"],
            effect=docs[args.goal]["group"],
        )
        return result, 2 if args.write or args.check else 0
    choices = {codes[x] for x in evidence.values() if x}
    if (
        len(choices) != 1
        or None in evidence.values()
        or "conflicting_signals" in issues
    ):
        return result, 2
    key = choices.pop()
    doc = docs[key]
    text = (
        "# "
        + doc["notice"][args.lang]
        + "\n\n"
        + f"<!-- no-claude-project/{key} v{catalog['version']} {args.lang} -->\n"
    )
    result.update(template=key, source=doc["path"], effect="voluntary", file=filename)
    if args.write and args.write != key:
        issues.append("template_mismatch")
        return result, 2
    dest = root / filename
    if dest.exists() or dest.is_symlink():
        try:
            equal = read(dest) == text
        except (OSError, ValueError):
            equal = False
        if equal and not [i for i in issues if i != "review_existing_mention"]:
            result["status"] = "present"
            return result, 0
        if not equal:
            issues.append("existing_file_differs")
        return result, 2
    result["preview"] = text
    if issues:
        return result, 2
    result["status"] = "proposed"
    if args.check:
        return result, 1
    if args.write:
        with dest.open("x", encoding="utf-8", newline="\n") as out:
            out.write(text)
        result.update(status="created", changes=[filename])
    return result, 0


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("project", type=Path)
    p.add_argument("--lang", choices=("en", "zh"), default="en")
    p.add_argument(
        "--goal",
        default="notice",
        choices=["notice"] + [k for k in docs if k not in notices],
    )
    action = p.add_mutually_exclusive_group()
    action.add_argument("--write", choices=notices, metavar="NOTICE_ID")
    action.add_argument("--check", action="store_true")
    try:
        result, status = run(p.parse_args())
    except (ValueError, OSError, RuntimeError):
        result, status = (
            {
                "schema": 1,
                "status": "review",
                "issues": ["cannot_read_or_create"],
                "changes": [],
            },
            2,
        )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return status


if __name__ == "__main__":
    sys.exit(main())
