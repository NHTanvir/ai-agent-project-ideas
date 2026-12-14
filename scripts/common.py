"""Shared loading for validate.py, render.py and check_links.py."""

from __future__ import annotations

import re
import tomllib
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
DIFFICULTIES = ("beginner", "intermediate", "advanced")
COSTS = ("free", "low", "paid")
SECTIONS = ("Problem", "Users", "Inputs and tools", "Build steps", "Done when", "Risks")
REQUIRED = (
    "title",
    "slug",
    "category",
    "difficulty",
    "local_llm",
    "cost",
    "data_leaves_machine",
    "updated",
)
SENSITIVE_TAGS = ("pii", "health", "money")


@dataclass
class Idea:
    path: Path
    meta: dict[str, Any]
    headings: list[str] = field(default_factory=list)
    sections: dict[str, str] = field(default_factory=dict)
    error: str = ""

    @property
    def slug(self) -> str:
        return str(self.meta.get("slug", self.path.stem))

    @property
    def tags(self) -> list[str]:
        raw = self.meta.get("tags", [])
        return [str(tag) for tag in raw] if isinstance(raw, list) else []


def parse_idea(path: Path) -> Idea:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.DOTALL)
    if not match:
        return Idea(path, {}, error="missing frontmatter")
    try:
        meta = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        return Idea(path, {}, error=f"invalid YAML: {exc}")
    if not isinstance(meta, dict):
        return Idea(path, {}, error="frontmatter is not a mapping")
    if isinstance(meta.get("updated"), date):
        meta["updated"] = meta["updated"].isoformat()
    idea = Idea(path, meta)
    current = ""
    for line in match.group(2).splitlines():
        if line.startswith("## "):
            current = line[3:].strip()
            idea.headings.append(current)
            idea.sections[current] = ""
        elif current:
            idea.sections[current] += line + "\n"
    idea.sections = {name: body.strip() for name, body in idea.sections.items()}
    return idea


def load_ideas(root: Path = ROOT) -> list[Idea]:
    return [parse_idea(path) for path in sorted((root / "ideas").glob("*/*.md"))]


def load_toml(root: Path, name: str) -> dict[str, Any]:
    return tomllib.loads((root / "data" / name).read_text(encoding="utf-8"))


def load_categories(root: Path = ROOT) -> list[tuple[str, str]]:
    table = load_toml(root, "categories.toml")
    return [(item["slug"], item["description"]) for item in table["category"]]


def load_paths(root: Path = ROOT) -> list[dict[str, Any]]:
    return list(load_toml(root, "paths.toml")["path"])
