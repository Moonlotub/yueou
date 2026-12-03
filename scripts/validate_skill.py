#!/usr/bin/env python3
import argparse
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SKILL_DIR = ROOT / "skills" / "youth-campus-fiction"
REQUIRED_REFERENCES = [
    "style-profile.md",
    "seasonal-modes.md",
    "story-engine.md",
    "corpus-index.md",
    "chapter-title-signals.md",
    "calibration-protocol.md",
]


def fail(message: str) -> None:
    print(f"Validation failed: {message}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate a Skill directory")
    parser.add_argument(
        "--skill-dir",
        type=Path,
        default=DEFAULT_SKILL_DIR,
        help="Skill directory containing SKILL.md",
    )
    parser.add_argument(
        "--single-file",
        action="store_true",
        help="Validate a self-contained Skill without references",
    )
    args = parser.parse_args()

    skill_dir = args.skill_dir.resolve()
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        fail(f"missing {skill_file}")

    text = skill_file.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        fail("SKILL.md must start with YAML frontmatter")

    try:
        end = lines.index("---", 1)
    except ValueError:
        fail("YAML frontmatter is not closed")

    metadata = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            fail(f"invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        metadata[key.strip()] = value.strip()

    name = metadata.get("name", "")
    description = metadata.get("description", "")
    if not re.fullmatch(r"[a-z0-9-]+", name):
        fail("name must contain only lowercase letters, digits, and hyphens")
    if name != skill_dir.name:
        fail(f"name '{name}' does not match directory '{skill_dir.name}'")
    if not description:
        fail("description is required")
    if len(description) > 1024:
        fail("description must be at most 1024 characters")

    body = lines[end + 1 :]
    if len(body) >= 500:
        fail("SKILL.md body must contain fewer than 500 lines")

    combined = text
    required_references = [] if args.single_file else REQUIRED_REFERENCES
    if not args.single_file:
        combined += "\n" + "\n".join(
            path.read_text(encoding="utf-8")
            for path in (skill_dir / "references").glob("*.md")
        )
    if "TODO:" in combined or "TBD:" in combined:
        fail("unfinished TODO/TBD marker found")

    for filename in required_references:
        path = skill_dir / "references" / filename
        if not path.is_file():
            fail(f"missing reference: {filename}")

    print("Skill validation passed.")
    print(f"name: {name}")
    print(f"description length: {len(description)}")
    print(f"body lines: {len(body)}")
    print(f"references: {len(required_references)}")
    print(f"mode: {'single-file' if args.single_file else 'package'}")


if __name__ == "__main__":
    main()
