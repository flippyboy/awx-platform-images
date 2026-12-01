#!/usr/bin/env python3
"""Keep the automated release notes honest.

``check``: after Claude edited the working tree, confirm it only changed the
``## Notes`` section of the planned release notes. Everything above that
heading (pins, upstream commit list) is generated and must stay byte-for-byte
the same as the committed file. Any other change fails the check; the
workflow then discards Claude's edits.

``fallback``: for each planned notes file whose ``## Notes`` still holds the
template placeholder, write the plan's reasons instead, so a release never
ships with the placeholder (for example when the Claude step failed).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

HEADING = "## Notes"
PLACEHOLDER = "_Agent/human: add a short narrative"


def _git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], capture_output=True, text=True, check=True
    ).stdout


def _head_part(text: str) -> str:
    idx = text.rfind("\n" + HEADING + "\n")
    return text if idx == -1 else text[: idx + 1]


def check(plan: dict) -> list[str]:
    allowed = {e["notes"] for e in plan["components"]}
    problems = []
    # Untracked files are not checked: the workflow stages only the planned
    # notes files, so nothing else can reach the commit.
    changed = [p for p in _git("diff", "--name-only", "HEAD").splitlines() if p]
    for path in changed:
        if path not in allowed:
            problems.append(f"edited {path} (only the planned notes may change)")
            continue
        before = _git("show", f"HEAD:{path}")
        after = Path(path).read_text(encoding="utf-8")
        if _head_part(before) != _head_part(after):
            problems.append(f"{path}: changed text above '{HEADING}'")
        if ("\n" + HEADING + "\n") not in after:
            problems.append(f"{path}: removed the '{HEADING}' heading")
    return problems


def fallback(plan: dict) -> list[str]:
    filled = []
    for entry in plan["components"]:
        path = Path(entry["notes"])
        text = path.read_text(encoding="utf-8")
        if PLACEHOLDER not in text:
            continue
        head = _head_part(text)
        reasons = "; ".join(entry["reasons"])
        body = (
            f"{HEADING}\n\nAutomated weekly cut ({reasons}). "
            "The commit list above is the upstream changelog.\n"
        )
        path.write_text(head + body, encoding="utf-8")
        filled.append(str(path))
    return filled


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("command", choices=["check", "fallback"])
    ap.add_argument("--plan", type=Path, required=True)
    args = ap.parse_args()
    plan = json.loads(args.plan.read_text(encoding="utf-8"))

    if args.command == "check":
        problems = check(plan)
        for p in problems:
            print(f"::warning::notes-guard: {p}")
        return 1 if problems else 0

    for path in fallback(plan):
        print(f"filled placeholder notes in {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
