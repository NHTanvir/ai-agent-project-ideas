from __future__ import annotations

import json
from pathlib import Path

from common import ROOT, load_ideas
from conftest import GOOD_IDEA, write_idea
from render import ideas_json, outputs


def test_render_is_deterministic(repo: Path) -> None:
    assert outputs(repo) == outputs(repo)


def test_ideas_json_keys_stable(repo: Path) -> None:
    rows = json.loads(ideas_json(load_ideas(repo)))
    assert list(rows[0]) == [
        "slug",
        "title",
        "category",
        "difficulty",
        "local_llm",
        "cost",
        "data_leaves_machine",
        "tags",
        "path",
        "updated",
    ]
    assert rows[0]["path"] == "ideas/software-development/sample-idea.md"


def test_readme_drift_detected(repo: Path) -> None:
    before = outputs(repo)[repo / "README.md"]
    write_idea(repo, GOOD_IDEA.replace("title: Sample idea", "title: Renamed idea"))
    assert outputs(repo)[repo / "README.md"] != before


def test_readme_lists_ideas_by_category_with_links(repo: Path) -> None:
    readme = outputs(repo)[repo / "README.md"]
    assert "[Sample idea](ideas/software-development/sample-idea.md)" in readme
    assert "| beginner | yes | free | no |" in readme


def test_filtered_pages(repo: Path) -> None:
    files = outputs(repo)
    assert "Sample idea" in files[repo / "docs" / "local-llm-projects.md"]
    assert "0 ideas." in files[repo / "docs" / "personal-data-risks.md"]


def test_committed_generated_files_are_up_to_date() -> None:
    for path, text in outputs(ROOT).items():
        assert path.read_text(encoding="utf-8") == text, (
            f"{path.name} is out of date: run render.py"
        )


def test_real_list_has_100_ideas() -> None:
    assert len(load_ideas(ROOT)) == 100
    data = json.loads((ROOT / "ideas.json").read_text(encoding="utf-8"))
    assert len({row["slug"] for row in data}) == 100
