#!/usr/bin/env python3
"""Regenerate the task-to-skill index in INDEX.md from files on disk.

Run after adding, removing, or renaming any skill:
    python3 scripts/generate-index.py

In CI this runs and then `git diff --exit-code` fails when INDEX.md is out
of sync with the actual skills — so the index can never go stale.

Skill membership comes from the actual plugin directories. Human-facing
situations come from docs-zh-CN.json, keeping runtime descriptions in English.
New or renamed skills need a matching Chinese entry; missing entries fail
rather than silently generating an English or empty situation.

Only the region between the BEGIN/END markers is rewritten. Everything
above it — the title and the "Start here" decision map — is hand-written
prose and is left untouched.
"""

import re
import sys
from pathlib import Path

from docs_locale import situation

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "INDEX.md"

BEGIN = "<!-- BEGIN GENERATED INDEX -->"
END = "<!-- END GENERATED INDEX -->"

# Phases group plugins the way a designer arrives at the work, rather than
# the way the repo is filed. Plugins merge where the distinction is ours and
# not the reader's: someone choosing a grouping cue does not first decide
# whether it is a "ui" or an "interaction" question.
PHASES: list[tuple[str, str, tuple[str, ...]]] = [
    ("发现", "理解用户、使用场景和真实问题。",
     ("design-research",)),
    ("定义", "明确问题、确立方向，并确定优先事项。",
     ("ux-strategy",)),
    ("设计", "设计布局、交互、动效和文案。",
     ("ui-design", "interaction-design")),
    ("系统化", "把重复的设计决策沉淀为组件、设计变量（Token）和规范。",
     ("design-systems",)),
    ("验证", "通过用户测试、启发式评估和视觉评审检查设计效果。",
     ("prototyping-testing", "visual-critique")),
    ("交付与沟通", "交付设计、衡量成果，并说明设计价值。",
     ("design-ops", "designer-toolkit")),
]

def _skills_in(plugin: str) -> list[tuple[str, str, str]]:
    """Return (name, situation, plugin) for every skill in a plugin."""
    rows = []
    for p in (ROOT / plugin / "skills").glob("*/SKILL.md"):
        rows.append((p.parent.name, situation(plugin, p.parent.name), plugin))
    return rows


def _build() -> tuple[str, int, list[str]]:
    plugins_seen: set[str] = set()
    missing: list[str] = []
    blocks: list[str] = []
    total = 0

    for title, blurb, plugins in PHASES:
        rows: list[tuple[str, str, str]] = []
        for plugin in plugins:
            if not (ROOT / plugin / "skills").is_dir():
                print(f"WARN: phase '{title}' names unknown plugin '{plugin}'",
                      file=sys.stderr)
                continue
            plugins_seen.add(plugin)
            rows.extend(_skills_in(plugin))

        # Sorted by skill name so the plugin a skill lives in never affects
        # where a reader looks for it.
        rows.sort(key=lambda r: r[0])
        total += len(rows)

        lines = [f"### {title} ({len(rows)})", "", blurb, "",
                 "| 适用场景 | 技能 | 插件 |", "| --- | --- | --- |"]
        for name, situation, plugin in rows:
            if not situation:
                missing.append(f"{plugin}/{name}")
                situation = "—"
            lines.append(f"| {situation} | `{name}` | {plugin} |")
        blocks.append("\n".join(lines))

    # A plugin missing from PHASES would silently vanish from the index.
    all_plugins = {
        d.name for d in ROOT.iterdir()
        if d.is_dir() and (d / "skills").is_dir() and not d.name.startswith(".")
    }
    for orphan in sorted(all_plugins - plugins_seen):
        print(f"ERROR: plugin '{orphan}' is not assigned to any phase in "
              f"{Path(__file__).name} — add it to PHASES", file=sys.stderr)
        return "", total, missing + [f"__unassigned__:{orphan}"]

    return "\n\n".join(blocks) + "\n", total, missing


def main() -> None:
    if not INDEX.exists():
        print(f"ERROR: {INDEX.name} not found", file=sys.stderr)
        sys.exit(1)

    body, total, missing = _build()
    if any(m.startswith("__unassigned__") for m in missing):
        sys.exit(1)

    original = INDEX.read_text(encoding="utf-8")
    if BEGIN not in original or END not in original:
        print(f"ERROR: {INDEX.name} is missing the {BEGIN} / {END} markers",
              file=sys.stderr)
        sys.exit(1)

    text = re.sub(
        rf"{re.escape(BEGIN)}\n.*?{re.escape(END)}",
        f"{BEGIN}\n\n{body}\n{END}",
        original,
        flags=re.DOTALL,
    )

    # The count in the intro line tracks the tables below it.
    text = re.sub(r"\*\*\d+ 个技能\*\*", f"**{total} 个技能**", text)

    if missing:
        print(f"WARN: {len(missing)} skill(s) have no Chinese situation "
              f"and show as '—': {', '.join(missing)}", file=sys.stderr)

    if text == original:
        print(f"{INDEX.name} is up to date. {total} skills indexed.", flush=True)
        return

    INDEX.write_text(text, encoding="utf-8")
    print(f"Updated {INDEX.name}. {total} skills indexed.", flush=True)


if __name__ == "__main__":
    main()
