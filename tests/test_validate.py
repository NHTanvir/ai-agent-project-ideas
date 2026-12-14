from __future__ import annotations

from pathlib import Path

from conftest import GOOD_IDEA, write_idea
from validate import validate


def test_good_idea_passes(repo: Path) -> None:
    assert validate(repo) == []


def test_missing_required_field_fails(repo: Path) -> None:
    write_idea(repo, GOOD_IDEA.replace("cost: free\n", ""))
    assert any("missing required field 'cost'" in p for p in validate(repo))


def test_difficulty_and_cost_enums(repo: Path) -> None:
    write_idea(repo, GOOD_IDEA.replace("beginner", "expert").replace("cost: free", "cost: cheap"))
    problems = " ".join(validate(repo))
    assert "difficulty must be one of" in problems
    assert "cost must be one of" in problems


def test_slug_unique_and_matches_filename(repo: Path) -> None:
    write_idea(repo, GOOD_IDEA, name="other-name")
    problems = validate(repo)
    assert any("slug must be kebab-case and equal the filename" in p for p in problems)
    assert any("duplicate slug" in p for p in problems)


def test_required_sections_in_order(repo: Path) -> None:
    swapped = GOOD_IDEA.replace("## Problem", "## TMP").replace("## Users", "## Problem")
    write_idea(repo, swapped.replace("## TMP", "## Users"))
    assert any("sections must be exactly, in order" in p for p in validate(repo))


def test_pii_tag_requires_risks_text(repo: Path) -> None:
    text = GOOD_IDEA.replace("tags: [git]", "tags: [pii]")
    short = text.replace(text.split("## Risks\n\n")[1].strip(), "Careful.")
    write_idea(repo, short)
    assert any("sensitive tag needs a Risks text" in p for p in validate(repo))


def test_empty_risks_fails(repo: Path) -> None:
    text = GOOD_IDEA.split("## Risks")[0] + "## Risks\n\n"
    write_idea(repo, text)
    assert any("section 'Risks' is empty" in p for p in validate(repo))


def test_data_leaves_machine_requires_a_sent_statement(repo: Path) -> None:
    write_idea(repo, GOOD_IDEA.replace("data_leaves_machine: false", "data_leaves_machine: true"))
    assert any("must say what is sent where" in p for p in validate(repo))
    ok = GOOD_IDEA.replace("data_leaves_machine: false", "data_leaves_machine: true").replace(
        "Some risk text", "The diff is sent to a hosted model. Some risk text"
    )
    write_idea(repo, ok)
    assert validate(repo) == []


def test_step_and_done_when_counts(repo: Path) -> None:
    write_idea(repo, GOOD_IDEA.replace("5. Five\n", "").replace("- [ ] C\n", ""))
    problems = " ".join(validate(repo))
    assert "needs 5-8 numbered steps" in problems
    assert "at least 3" in problems


def test_local_llm_cannot_be_paid(repo: Path) -> None:
    write_idea(repo, GOOD_IDEA.replace("cost: free", "cost: paid"))
    assert any("local_llm ideas cannot have cost 'paid'" in p for p in validate(repo))


def test_references_are_checked(repo: Path) -> None:
    bad = GOOD_IDEA.replace("updated:", 'references: [{repo: "nope", note: "x"}]\nupdated:')
    write_idea(repo, bad)
    assert any("must look like owner/name" in p for p in validate(repo))


def test_paths_reference_existing_slugs(repo: Path) -> None:
    (repo / "data" / "paths.toml").write_text(
        '[[path]]\nid = "p"\ntitle = "t"\ndescription = "d"\nslugs = ["ghost"]\n'
    )
    assert any("unknown slug 'ghost'" in p for p in validate(repo))


def test_bad_frontmatter_is_reported_not_raised(repo: Path) -> None:
    write_idea(repo, "no frontmatter here")
    assert any("missing frontmatter" in p for p in validate(repo))
    write_idea(repo, "---\nkey: [unclosed\n---\nbody")
    assert any("invalid YAML" in p for p in validate(repo))


def test_real_ideas_all_validate() -> None:
    from common import ROOT

    assert validate(ROOT) == []
