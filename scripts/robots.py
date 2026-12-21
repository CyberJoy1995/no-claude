"""Print a candidate robots.txt. No network or write operations."""

import argparse
from pathlib import Path


def merge(old, mode):
    agents = {
        "training": ["ClaudeBot"],
        "search": ["Claude-SearchBot"],
        "background": ["ClaudeBot", "Claude-SearchBot"],
    }[mode]
    seen = set()
    pending = False
    for line in old.lstrip("\ufeff").splitlines():
        key, sep, value = line.partition("#")[0].partition(":")
        if sep and key.strip().lower() == "user-agent":
            seen.add(value.strip().lower())
            pending = True
        elif sep and key.strip().lower() in {"allow", "disallow"}:
            pending = False
    if pending:
        raise ValueError(
            "Final group has no access rule. Resolve manually before adding groups."
        )
    if any(bot.lower() in seen for bot in agents):
        raise ValueError("Existing target group. Review path rules manually.")
    result = (
        (old + ("\n" if old.endswith("\n") else "\n\n") if old else "")
        + "\n\n".join("User-agent: " + bot + "\nDisallow: /" for bot in agents)
        + "\n"
    )
    if len(result.encode()) > 512000:
        raise ValueError("Over 500 KiB. Review manually.")
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--file", type=Path)
    p.add_argument(
        "--mode", choices=["training", "search", "background"], default="background"
    )
    args = p.parse_args()
    try:
        print(
            merge(
                args.file.read_text(encoding="utf-8") if args.file else "", args.mode
            ),
            end="",
        )
    except (OSError, ValueError) as e:
        p.error(str(e))
