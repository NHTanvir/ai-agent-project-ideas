from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pytest
from check_links import Problem, RateLimitedError, check_all, check_repo, check_url, report
from common import load_ideas
from conftest import GOOD_IDEA, write_idea

NOW = datetime(2026, 12, 14, tzinfo=UTC)


def _fetch(status: int = 200, **data: Any) -> Any:
    body = {"license": {"key": "mit"}, "archived": False, "pushed_at": "2026-11-01T00:00:00Z"}
    body.update(data)

    def fetch(url: str, method: str) -> tuple[int, dict[str, Any]]:
        return status, body

    return fetch


def test_healthy_repo_has_no_problem() -> None:
    assert check_repo("a/b", _fetch(), NOW) is None


def test_archived_reference_reported() -> None:
    assert check_repo("a/b", _fetch(archived=True), NOW) == "repository is archived"


def test_missing_repo_and_unexpected_status() -> None:
    assert check_repo("a/b", _fetch(404), NOW) == "repository not found"
    assert "HTTP 500" in str(check_repo("a/b", _fetch(500), NOW))


def test_stale_and_unlicensed_reported() -> None:
    assert "over two years" in str(check_repo("a/b", _fetch(pushed_at="2023-01-01T00:00:00Z"), NOW))
    assert check_repo("a/b", _fetch(license=None), NOW) == "repository has no license"


def test_url_falls_back_to_get_after_405() -> None:
    calls: list[str] = []

    def fetch(url: str, method: str) -> tuple[int, dict[str, Any]]:
        calls.append(method)
        return (405, {}) if method == "HEAD" else (200, {})

    assert check_url("https://example.com", fetch) is None
    assert calls == ["HEAD", "GET"]
    assert check_url("https://example.com", lambda u, m: (404, {})) == "HTTP 404"


def test_check_all_reports_each_broken_reference_once(repo: Path) -> None:
    refs = 'references: [{repo: "a/b", note: "x"}]\nupdated:'
    write_idea(repo, GOOD_IDEA.replace("updated:", refs))
    calls: list[str] = []

    def fetch(url: str, method: str) -> tuple[int, dict[str, Any]]:
        calls.append(url)
        return 404, {}

    problems = check_all(load_ideas(repo), fetch, NOW)
    assert problems == [Problem("sample-idea", "a/b", "repository not found")]
    assert len(calls) == 1


def test_rate_limit_exits_3_without_marking(
    repo: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    import check_links

    def limited(url: str, method: str) -> tuple[int, dict[str, Any]]:
        raise RateLimitedError(url)

    monkeypatch.setattr(check_links, "http_fetch", limited)
    monkeypatch.setattr(check_links, "load_ideas", lambda: load_ideas(repo))
    write_idea(
        repo, GOOD_IDEA.replace("updated:", 'references: [{repo: "a/b", note: "x"}]\nupdated:')
    )
    assert check_links.main([]) == 3
    captured = capsys.readouterr()
    assert "no entry was marked broken" in captured.err
    assert "Broken" not in captured.out


def test_report_text() -> None:
    assert report([]) == "All references are fine.\n"
    assert "- `a/b` in `slug`: gone" in report([Problem("slug", "a/b", "gone")])
