#!/usr/bin/env python3
"""Package the maintained foundation skills for local plugin preview."""
import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent.parent
SKILLS = {
    "campaign-creative-concept",
    "campaign-asset-planning",
    "campaign-key-visual",
    "campaign-interaction-feel",
    "campaign-motion-design",
    "campaign-visual-review",
    "campaign-h5-art-direction",
    "prototype-to-ui",
    "mobile-web-art-direction",
    "business-logic-design",
    "mock-data-design",
    "interactive-web-implementation",
    "interaction-verification",
    "visual-quality-review",
    "op-admin-design", "op-html-preview", "interactive-html-preview",
    "prototype-strategy", "ui-art-direction", "design-reference-intake",
    "figma-native-ui", "wireframe-spec", "layout-grid", "visual-hierarchy",
    "typography-scale", "color-system", "icon-system", "component-spec",
    "critique-composition", "user-flow-diagram", "figma-flow-annotations",
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--campaign-only", action="store_true", help="Package mobile foundations and campaign specialists only")
    args = parser.parse_args()
    selected = SKILLS if not args.campaign_only else {name for name in SKILLS if name.startswith("campaign-")} | {
        "prototype-to-ui", "mobile-web-art-direction", "business-logic-design",
        "mock-data-design", "interactive-web-implementation", "interaction-verification", "visual-quality-review",
    }
    folders = [p.parent for p in ROOT.glob("*/skills/*/SKILL.md") if p.parent.name in selected]
    if {p.name for p in folders} != selected:
        raise SystemExit("Missing foundation skill")
    files = sorted({p for folder in folders for p in folder.rglob("*") if p.is_file()} | {ROOT / "LICENSE"})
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
