"""Chinese display text for human documentation; never used as AI instructions."""

import json
from pathlib import Path

DATA = json.loads(Path(__file__).with_name("docs-zh-CN.json").read_text(encoding="utf-8"))


def _entry(kind: str, plugin: str, name: str):
    key = f"{plugin}/{name}"
    try:
        return DATA[kind][key]
    except KeyError as exc:
        raise ValueError(f"Missing Chinese documentation entry: {kind}.{key}; "
                         "update scripts/docs-zh-CN.json") from exc


def description(kind: str, plugin: str, name: str) -> str:
    """Require an explicit translation so generated docs cannot regress to English."""
    value = _entry(kind, plugin, name)
    return value["description"] if isinstance(value, dict) else value


def situation(plugin: str, name: str) -> str:
    return _entry("skills", plugin, name)["situation"]
