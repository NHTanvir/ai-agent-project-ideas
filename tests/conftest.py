from __future__ import annotations

import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

GOOD_IDEA = """---
title: Sample idea
slug: sample-idea
category: software-development
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [git]
updated: 2026-12-14
---

## Problem

A problem.

## Users

Some users.

## Inputs and tools

Inputs.

## Build steps

1. One
2. Two
3. Three
4. Four
5. Five

## Done when

- [ ] A
- [ ] B
- [ ] C

## Risks

Some risk text that is long enough to count as a real risk description.
"""


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A minimal copy of the data files plus one good idea."""
    (tmp_path / "data").mkdir()
    for name in ("categories.toml", "readme_head.md", "readme_tail.md"):
        shutil.copy(ROOT / "data" / name, tmp_path / "data" / name)
    (tmp_path / "data" / "paths.toml").write_text(
        '[[path]]\nid = "p"\ntitle = "Path"\ndescription = "d"\nslugs = ["sample-idea"]\n'
    )
    folder = tmp_path / "ideas" / "software-development"
    folder.mkdir(parents=True)
    (folder / "sample-idea.md").write_text(GOOD_IDEA)
    (tmp_path / "docs").mkdir()
    return tmp_path


def write_idea(repo: Path, text: str, name: str = "sample-idea") -> None:
    (repo / "ideas" / "software-development" / f"{name}.md").write_text(text)
