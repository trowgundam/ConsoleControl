#!/usr/bin/env python3
"""Validate the portable structure and routing of this skill."""

from __future__ import annotations

import re
import sys
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parent.parent
SKILL_FILE = SKILL_ROOT / "SKILL.md"
OPENAI_FILE = SKILL_ROOT / "agents" / "openai.yaml"
REFERENCES_DIR = SKILL_ROOT / "references"
EXPECTED_NAME = "play-pokemon-firered-leafgreen"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def relative_markdown_links(markdown: str) -> set[str]:
    links = set()
    for target in re.findall(r"\[[^]]*\]\(([^)]+)\)", markdown):
        if "://" not in target and not target.startswith("#"):
            links.add(target.split("#", 1)[0])
    return links


def main() -> None:
    if not SKILL_FILE.is_file():
        fail("SKILL.md is missing")
    if not OPENAI_FILE.is_file():
        fail("agents/openai.yaml is missing")
    if not REFERENCES_DIR.is_dir():
        fail("references/ is missing")

    skill_text = SKILL_FILE.read_text(encoding="utf-8")
    openai_text = OPENAI_FILE.read_text(encoding="utf-8")
    all_markdown = [SKILL_FILE, *sorted(REFERENCES_DIR.glob("*.md"))]

    if not skill_text.startswith("---\n"):
        fail("SKILL.md does not start with YAML frontmatter")
    frontmatter_end = skill_text.find("\n---\n", 4)
    if frontmatter_end == -1:
        fail("SKILL.md frontmatter is not closed")
    frontmatter = skill_text[4:frontmatter_end]
    if f"name: {EXPECTED_NAME}" not in frontmatter:
        fail(f"frontmatter name is not {EXPECTED_NAME}")
    if not re.search(r"^description:\s+\S", frontmatter, re.MULTILINE):
        fail("frontmatter description is missing")
    if "FireRed" not in frontmatter or "LeafGreen" not in frontmatter:
        fail("frontmatter description must cover both FireRed and LeafGreen")
    if f"${EXPECTED_NAME}" not in openai_text:
        fail("agents/openai.yaml default prompt does not name the skill")

    for path in all_markdown:
        text = path.read_text(encoding="utf-8")
        if "TODO" in text or "[TODO" in text:
            fail(f"unfinished scaffold marker in {path.relative_to(SKILL_ROOT)}")
        for target in relative_markdown_links(text):
            if target.startswith("../"):
                fail(
                    f"external local dependency in "
                    f"{path.relative_to(SKILL_ROOT)}: {target}"
                )
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                fail(
                    f"broken local link in {path.relative_to(SKILL_ROOT)}: {target}"
                )

    reference_files = {
        path.relative_to(SKILL_ROOT).as_posix()
        for path in REFERENCES_DIR.glob("*.md")
    }
    routed_references = {
        target
        for target in relative_markdown_links(skill_text)
        if target.startswith("references/")
    }
    missing_routes = reference_files - routed_references
    unknown_routes = routed_references - reference_files
    if missing_routes:
        fail(f"unrouted references: {', '.join(sorted(missing_routes))}")
    if unknown_routes:
        fail(f"routes to unknown references: {', '.join(sorted(unknown_routes))}")

    print(
        f"Validated {EXPECTED_NAME}: "
        f"{len(reference_files)} routed references and all local links resolve."
    )


if __name__ == "__main__":
    main()
