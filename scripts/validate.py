"""Validate every idea file and data/*.toml. Exit 1 and print each problem if any fail.

Usage: python scripts/validate.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from common import (
    COSTS,
    DIFFICULTIES,
    REQUIRED,
    ROOT,
    SECTIONS,
    SENSITIVE_TAGS,
    Idea,
    load_categories,
    load_ideas,
    load_paths,
)

SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
STEP = re.compile(r"^\d+\. ", re.MULTILINE)
CHECK = re.compile(r"^- \[ \] ", re.MULTILINE)
MIN_RISKS_SENSITIVE = 40
SENDS = re.compile(r"\b(?:sent|send|sends|upload|uploaded|uploads)\b", re.IGNORECASE)


def check_idea(idea: Idea, categories: set[str]) -> list[str]:
    name = f"{idea.path.parent.name}/{idea.path.name}"
    if idea.error:
        return [f"{name}: {idea.error}"]
    meta, problems = idea.meta, []
    for key in REQUIRED:
        if key not in meta or meta[key] in (None, ""):
            problems.append(f"{name}: missing required field '{key}'")
    if problems:
        return problems
    if not SLUG.match(str(meta["slug"])) or meta["slug"] != idea.path.stem:
        problems.append(f"{name}: slug must be kebab-case and equal the filename")
    if meta["category"] != idea.path.parent.name or meta["category"] not in categories:
        problems.append(f"{name}: category must match its folder and data/categories.toml")
    if meta["difficulty"] not in DIFFICULTIES:
        problems.append(f"{name}: difficulty must be one of {', '.join(DIFFICULTIES)}")
    if meta["cost"] not in COSTS:
        problems.append(f"{name}: cost must be one of {', '.join(COSTS)}")
    for flag in ("local_llm", "data_leaves_machine"):
        if not isinstance(meta[flag], bool):
            problems.append(f"{name}: {flag} must be true or false")
    if not DATE.match(str(meta["updated"])):
        problems.append(f"{name}: updated must be YYYY-MM-DD")
    if meta["local_llm"] is True and meta["cost"] == "paid":
        problems.append(f"{name}: local_llm ideas cannot have cost 'paid'")
    if list(idea.headings) != list(SECTIONS):
        problems.append(f"{name}: sections must be exactly, in order: {', '.join(SECTIONS)}")
        return problems
    for section in SECTIONS:
        if not idea.sections[section]:
            problems.append(f"{name}: section '{section}' is empty")
    steps = len(STEP.findall(idea.sections["Build steps"]))
    if not 5 <= steps <= 8:
        problems.append(f"{name}: 'Build steps' needs 5-8 numbered steps, found {steps}")
    if len(CHECK.findall(idea.sections["Done when"])) < 3:
        problems.append(f"{name}: 'Done when' needs at least 3 '- [ ]' items")
    if any(tag in idea.tags for tag in SENSITIVE_TAGS):
        if len(idea.sections["Risks"]) < MIN_RISKS_SENSITIVE:
            problems.append(
                f"{name}: sensitive tag needs a Risks text of {MIN_RISKS_SENSITIVE}+ characters"
            )
    if meta["data_leaves_machine"] is True and not SENDS.search(idea.sections["Risks"]):
        problems.append(
            f"{name}: data_leaves_machine is true, so Risks must say what is sent where"
        )
    problems += _check_references(name, meta.get("references", []))
    for tag in idea.tags:
        if not SLUG.match(tag):
            problems.append(f"{name}: tag '{tag}' must be lowercase kebab-case")
    return problems


def _check_references(name: str, refs: object) -> list[str]:
    if not isinstance(refs, list):
        return [f"{name}: references must be a list"]
    problems = []
    for ref in refs:
        has_repo = isinstance(ref, dict) and "repo" in ref
        has_url = isinstance(ref, dict) and "url" in ref
        if not (has_repo or has_url) or not ref.get("note"):
            problems.append(f"{name}: each reference needs 'repo' or 'url' plus a 'note'")
        elif has_repo and not REPO.match(str(ref["repo"])):
            problems.append(f"{name}: reference repo '{ref['repo']}' must look like owner/name")
        elif has_url and not str(ref["url"]).startswith("https://"):
            problems.append(f"{name}: reference url must start with https://")
    return problems


def validate(root: Path = ROOT) -> list[str]:
    categories = {slug for slug, _ in load_categories(root)}
    ideas = load_ideas(root)
    problems: list[str] = []
    seen: dict[str, Path] = {}
    for idea in ideas:
        problems += check_idea(idea, categories)
        slug = idea.slug
        if slug in seen:
            problems.append(f"{idea.path.name}: duplicate slug '{slug}' (also {seen[slug].name})")
        seen[slug] = idea.path
    for path in load_paths(root):
        for slug in path["slugs"]:
            if slug not in seen:
                problems.append(f"data/paths.toml: path '{path['id']}' lists unknown slug '{slug}'")
    return problems


def main() -> int:
    problems = validate()
    for problem in problems:
        print(problem)
    print(f"{len(load_ideas())} ideas checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
