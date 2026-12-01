#!/usr/bin/env python3
"""Decide which component images to cut, and at which calver.

Runs after ``propose-pins.py`` has written the proposed pins into ``pins.yaml``.
Compares them with the pins before the proposal (``--prev``) and with the files
each image is built from, then sets ``published.<component>.version`` in
``pins.yaml`` for every component that needs a cut. The edit is textual, so
comments and quoting survive.

Rules (see ``release/AGENTS.md`` and ``release/cadence.yaml``):

* ``platform-ui``: the ``ansible-ui`` pin moved, or its build inputs changed
  since the last ``platform-ui-v*`` tag.
* ``jewel-with-ui``: the ``jewel`` pin or public image digest moved, its build
  inputs changed since the last ``jewel-with-ui-v*`` tag, or ``platform-ui`` is
  being cut (the gateway always rebakes the new UI).
* ``awx``: only with ``components.awx.build: true`` and a moved ``awx`` pin.

Versions are ``YYYY.MM.DD`` for the UTC day, ``-N`` when that day's tag exists.

Prints the plan as JSON (``--json``) and as GitHub step outputs
(``--github-output``): ``release=true|false`` and ``components=<space list>``.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import date
from pathlib import Path
from typing import Callable

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import calver  # noqa: E402
import upstream  # noqa: E402

# Release order matters: jewel-with-ui bakes the platform-ui image.
ORDER = ("platform-ui", "jewel-with-ui", "awx")

BUILD_INPUTS = {
    "platform-ui": ["docker/platform-ui", "scripts/prepare-ui-context.sh"],
    "jewel-with-ui": ["docker/jewel", "scripts/prepare-jewel-context.sh"],
    "awx": ["docker/awx"],
}


def _published(pins: dict, component: str) -> dict:
    return (pins.get("published") or {}).get(component) or {}


def _comp(pins: dict, name: str) -> dict:
    return (pins.get("components") or {}).get(name) or {}


def next_free_version(
    current: str, today: date, tag_exists: Callable[[str], bool], component: str
) -> str:
    version = calver.next_image_version(current, today=today)
    while tag_exists(f"{component}-v{version}"):
        version = calver.next_image_version(version, today=today)
    return version


def plan(
    prev: dict,
    curr: dict,
    *,
    today: date,
    tag_exists: Callable[[str], bool],
    paths_changed: Callable[[str, list[str]], list[str]],
) -> dict:
    """Return the release plan. Pure apart from the two callbacks."""
    reasons: dict[str, list[str]] = {c: [] for c in ORDER}
    skipped: dict[str, str] = {}

    def input_changes(component: str) -> None:
        last = str(_published(prev, component).get("version") or "").strip()
        if not last:
            return
        tag = f"{component}-v{last}"
        if not tag_exists(tag):
            skipped.setdefault(f"{component}:paths", f"no tag {tag} to diff against")
            return
        files = paths_changed(tag, BUILD_INPUTS[component])
        if files:
            shown = ", ".join(files[:5]) + (" …" if len(files) > 5 else "")
            reasons[component].append(f"build inputs changed since {tag}: {shown}")

    # platform-ui
    if upstream.git_changed(_comp(prev, "ansible-ui"), _comp(curr, "ansible-ui")):
        reasons["platform-ui"].append("ansible-ui pin moved")
    input_changes("platform-ui")

    # jewel-with-ui
    pj, cj = _comp(prev, "jewel"), _comp(curr, "jewel")
    if upstream.git_changed(pj, cj):
        reasons["jewel-with-ui"].append("jewel pin moved")
    if upstream.image_changed(pj, cj) and not cj.get("build"):
        reasons["jewel-with-ui"].append("jewel public image digest moved")
    input_changes("jewel-with-ui")
    if reasons["platform-ui"]:
        reasons["jewel-with-ui"].append("rebake the new platform-ui")

    # awx (opt-in)
    if _comp(curr, "awx").get("build"):
        if upstream.git_changed(_comp(prev, "awx"), _comp(curr, "awx")):
            reasons["awx"].append("awx pin moved")
        input_changes("awx")
    else:
        skipped["awx"] = "components.awx.build is false"

    components = []
    ui_version = str(
        _published(curr, "jewel-with-ui").get("platform_ui_version")
        or _published(curr, "platform-ui").get("version")
        or ""
    )
    for name in ORDER:
        if not reasons[name]:
            continue
        current = str(_published(curr, name).get("version") or "")
        version = next_free_version(current, today, tag_exists, name)
        entry = {
            "component": name,
            "previous": current,
            "version": version,
            "git_tag": f"{name}-v{version}",
            "notes": f"release/notes/{name}-v{version}.md",
            "reasons": reasons[name],
        }
        if name == "platform-ui":
            ui_version = version
        if name == "jewel-with-ui":
            entry["platform_ui_version"] = ui_version
        components.append(entry)

    return {
        "release": bool(components),
        "date": today.isoformat(),
        "components": components,
        "skipped": skipped,
    }


def published_updates(release_plan: dict) -> dict[str, dict[str, str]]:
    updates: dict[str, dict[str, str]] = {}
    for entry in release_plan["components"]:
        fields = {"version": entry["version"]}
        if entry.get("platform_ui_version"):
            fields["platform_ui_version"] = entry["platform_ui_version"]
        updates[entry["component"]] = fields
    return updates


def _git(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=False
    )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--prev", type=Path, required=True, help="pins before the proposal")
    ap.add_argument("--pins", type=Path, default=Path("pins.yaml"), help="edited in place")
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--today", help="UTC date YYYY-MM-DD (tests); default today")
    ap.add_argument("--json", type=Path, help="write the plan here")
    ap.add_argument("--github-output", type=Path)
    ap.add_argument("--dry-run", action="store_true", help="do not edit pins.yaml")
    args = ap.parse_args()

    prev = yaml.safe_load(args.prev.read_text(encoding="utf-8"))
    text = args.pins.read_text(encoding="utf-8")
    curr = yaml.safe_load(text)
    today = date.fromisoformat(args.today) if args.today else calver.utc_today()

    def tag_exists(tag: str) -> bool:
        return _git(args.root, "rev-parse", "-q", "--verify", f"refs/tags/{tag}").returncode == 0

    def paths_changed(tag: str, paths: list[str]) -> list[str]:
        res = _git(args.root, "diff", "--name-only", tag, "HEAD", "--", *paths)
        if res.returncode != 0:
            raise SystemExit(f"git diff {tag} failed: {res.stderr.strip()}")
        return [line for line in res.stdout.splitlines() if line]

    release_plan = plan(
        prev, curr, today=today, tag_exists=tag_exists, paths_changed=paths_changed
    )

    if release_plan["release"] and not args.dry_run:
        new_text, _ = upstream.apply_published_versions(text, published_updates(release_plan))
        args.pins.write_text(new_text, encoding="utf-8")

    rendered = json.dumps(release_plan, indent=2)
    print(rendered)
    if args.json:
        args.json.write_text(rendered + "\n", encoding="utf-8")
    if args.github_output:
        names = " ".join(e["component"] for e in release_plan["components"])
        with args.github_output.open("a", encoding="utf-8") as fh:
            fh.write(f"release={'true' if release_plan['release'] else 'false'}\n")
            fh.write(f"components={names}\n")
            for e in release_plan["components"]:
                fh.write(f"{e['component'].replace('-', '_')}_version={e['version']}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
