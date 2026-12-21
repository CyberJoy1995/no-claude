"""Build public bundles from a tagged or reviewed Git tree, offline."""

import argparse
import hashlib
import subprocess
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=root)


def build(ref, destination):
    commit = git("rev-parse", "--verify", ref + "^{commit}").decode().strip()
    files = git("ls-tree", "-r", "--name-only", "-z", commit).decode().split("\0")
    files = sorted(filter(None, files))
    common = ["LICENSE"]
    packages = {
        "no-claude": [p for p in files if not p.startswith(".")],
        "notices": common + ["NO-CLAUDE.md", "badge.svg"] +
            [p for p in files if p.startswith("notices/")],
        "no-claude-proposal": ["LICENSE"] +
            [p for p in files if p.startswith("skills/no-claude-proposal/")],
    }
    destination.mkdir(parents=True, exist_ok=True)
    version = next(line.split('"')[1] for line in git("show", commit + ":CITATION.cff").decode().splitlines() if line.startswith("version:"))
    output = []
    for name, paths in packages.items():
        archive = destination / f"{name}-{version}.zip"
        with zipfile.ZipFile(archive, "x", compression=zipfile.ZIP_DEFLATED) as z:
            for path in sorted(paths):
                short = path.removeprefix("skills/no-claude-proposal/") if name == "no-claude-proposal" else path
                item = zipfile.ZipInfo(f"{name}/{short}")
                item.create_system = 3
                item.external_attr = 0o100644 << 16
                z.writestr(item, git("show", commit + ":" + path), compress_type=zipfile.ZIP_DEFLATED)
        output.append(archive)
    notice = destination / "NO-CLAUDE.md"
    with notice.open("xb") as f:
        f.write(git("show", commit + ":NO-CLAUDE.md"))
    output.append(notice)
    with (destination / "SHA256SUMS").open("x", encoding="utf-8") as f:
        for file in output:
            print(hashlib.sha256(file.read_bytes()).hexdigest(), file.name, sep="  ", file=f)
    print(commit, version, len(output), "files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--ref", default="HEAD")
    args = parser.parse_args()
    build(args.ref, args.destination)
