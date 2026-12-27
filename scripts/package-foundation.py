#!/usr/bin/env python3
"""Package the maintained foundation skills for local plugin preview."""
import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent.parent
GROUPS = json.loads((ROOT / "foundation.json").read_text(encoding="utf-8"))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--campaign-only", action="store_true", help="Package mobile foundations and campaign specialists only")
    args = parser.parse_args()
    selected = GROUPS["h5"] if args.campaign_only else [p for group in GROUPS.values() for p in group]
    folders = [ROOT / path for path in selected]
    if len(set(folders)) != len(folders) or any(
        ROOT not in path.resolve().parents or not (path / "SKILL.md").is_file() for path in folders
    ):
        raise SystemExit("Invalid or duplicate foundation skill")
    files = sorted({p for folder in folders for p in folder.rglob("*") if p.is_file()} | {ROOT / "LICENSE"})
    if any(ROOT not in path.resolve().parents or path.is_symlink() or
           (path.name != "LICENSE" and path.suffix not in {".md", ".json"}) for path in files):
        raise SystemExit("Only local Markdown and JSON references are allowed")
    output = args.output.resolve()
    if output in files:
        raise SystemExit("Output must not overwrite a source file")
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for path in files:
            info = ZipInfo(path.relative_to(ROOT).as_posix(), date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())
    print(f"Packaged {len(folders)} skills / {len(files)} files: {output}")

if __name__ == "__main__":
    main()
