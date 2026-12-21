"""Test the copied skill outside the catalogue. Targets are disposable directories."""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

base = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as work:
    target = Path(work) / "my sample"
    target.mkdir()
    skill = Path(work) / "standalone"
    shutil.copytree(base / "skills/no-claude-proposal", skill)

    def invoke(*args, status=0):
        cmd = [sys.executable, str(skill / "scripts/adopt.py"), str(target), *args]
        r = subprocess.run(
            cmd, check=False, cwd=work, text=True, encoding="utf-8", capture_output=True
        )
        assert r.returncode == status, (cmd, r.returncode, r.stdout, r.stderr)
        return json.loads(r.stdout)

    license = target / "LICENSE"
    notice = target / "NO-CLAUDE.md"
    manifest = target / "package.json"
    manifest.write_text('{"license":"MIT"}', encoding="utf-8")
    assert invoke("--write", "mit", status=2)["issues"] == ["missing_license_file"]
    manifest.unlink()
    assert invoke(status=2)["status"] == "review"
    pairs = {
        "mit": "MIT",
        "apache-2": "Apache-2.0",
        "bsd-2": "BSD-2-Clause",
        "bsd-3": "BSD-3-Clause",
        "gpl-3": "GPL-3.0-only",
        "agpl-3": "AGPL-3.0-or-later",
        "lgpl-3": "LGPL-3.0-only",
        "mpl-2": "MPL-2.0",
        "odbl": "ODbL-1.0",
        "odc-by": "ODC-By-1.0",
        "cc0": "CC0-1.0",
        **{
            "cc-by" + s: "CC-BY" + s.upper() + "-4.0"
            for s in ("", "-sa", "-nd", "-nc", "-nc-sa", "-nc-nd")
        },
    }
    for k, spdx in pairs.items():
        license.write_text("SPDX-License-Identifier: " + spdx, encoding="utf-8")
        before = license.read_bytes()
        for lang in ["zh", "en"]:
            plan = invoke("--lang", lang)
            assert (
                plan["template"] == k
                and plan["status"] == "proposed"
                and not notice.exists()
            )
            assert "Claude" in plan["preview"] and not plan["changes"]
            made = invoke("--lang", lang, "--write", k)
            assert (
                made["changes"] == ["NO-CLAUDE.md"]
                and notice.read_text(encoding="utf-8") == plan["preview"]
            )
            notice.unlink()
        assert license.read_bytes() == before
    for id in ["MIT OR Apache-2.0", "LicenseRef-MITNC-1.0", "MIT AND GPL-3.0-only"]:
        license.write_text("SPDX-License-Identifier: " + id, encoding="utf-8")
        assert (
            invoke("--write", "mit", status=2)["status"] == "review"
            and not notice.exists()
        )
    license.write_text(
        "MIT License\nPermission is hereby granted, free of charge\nThe software is provided",
        encoding="utf-8",
    )
    for f, content in [
        ("package.json", '{"license":"MIT"}'),
        ("Cargo.toml", '[package]\nlicense = "MIT"'),
        ("pyproject.toml", '[project]\nlicense = "MIT"'),
    ]:
        (target / f).write_text(content, encoding="utf-8")
        assert invoke()["evidence"][f] == "MIT"
    manifest.write_text('{"license":"Apache-2.0"}', encoding="utf-8")
    assert "conflicting_signals" in invoke("--write", "mit", status=2)["issues"]
    manifest.unlink()
    assert invoke("--write", "bsd-2", status=2)["status"] == "review"
    assert invoke("--check", status=1)["status"] == "proposed"
    for doc in json.loads((base / "kit/index.json").read_text(encoding="utf-8"))[
        "documents"
    ]:
        if doc["id"] not in pairs:
            assert invoke("--goal", doc["id"])["source"] == doc["path"]
    assert invoke("--goal", "api", "--write", "mit", status=2)["changes"] == []
    assert not notice.exists()
    assert invoke("--write", "mit")["status"] == "created"
    assert invoke("--write", "mit")["changes"] == []
    assert invoke("--check")["status"] == "present"
    notice.write_text("custom", encoding="utf-8")
    assert (
        invoke("--write", "mit", status=2)["changes"] == []
        and notice.read_bytes() == b"custom"
    )
    notice.unlink()
    if sys.platform != "win32":
        notice.symlink_to(license)
        assert invoke("--write", "mit", status=2)["changes"] == []
        notice.unlink()
    (target / "README.md").write_text("No Claude", encoding="utf-8")
    assert (
        invoke("--write", "mit", status=2)["status"] == "review" and not notice.exists()
    )
print(
    "OK · 17 notice IDs × 2 languages · 23 review routes · opt-in, conflicts, CI, preservation"
)
