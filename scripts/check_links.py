"""Check every reference in the idea files: repo exists, not archived, recently pushed, licensed.

Usage: python scripts/check_links.py [--report PATH]
Exit codes: 0 all fine, 1 broken references found, 3 rate limited (nothing is marked broken).
Set GITHUB_TOKEN to raise the API limit.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from typing import Any

from common import Idea, load_ideas

STALE_AFTER = timedelta(days=730)
Fetch = Callable[[str, str], tuple[int, dict[str, Any]]]


class RateLimitedError(Exception):
    """The API refused because the request budget is used up."""


@dataclass
class Problem:
    slug: str
    ref: str
    reason: str


def http_fetch(url: str, method: str) -> tuple[int, dict[str, Any]]:
    headers = {"User-Agent": "ai-agent-project-ideas-link-check", "Accept": "application/json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            body = response.read() if method == "GET" and "api.github.com" in url else b""
            return response.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as exc:
        remaining = exc.headers.get("X-RateLimit-Remaining")
        if exc.code == 429 or (exc.code == 403 and remaining == "0"):
            raise RateLimitedError(url) from exc
        return exc.code, {}
    except (urllib.error.URLError, TimeoutError) as exc:
        raise RateLimitedError(f"network error for {url}: {exc}") from exc


def check_repo(repo: str, fetch: Fetch, now: datetime) -> str | None:
    status, data = fetch(f"https://api.github.com/repos/{repo}", "GET")
    if status == 404:
        return "repository not found"
    if status != 200:
        return f"unexpected HTTP {status}"
    if data.get("archived"):
        return "repository is archived"
    if not data.get("license"):
        return "repository has no license"
    pushed = datetime.fromisoformat(str(data["pushed_at"]).replace("Z", "+00:00"))
    if now - pushed > STALE_AFTER:
        return f"last push {pushed.date()} is over two years ago"
    return None


def check_url(url: str, fetch: Fetch) -> str | None:
    status, _ = fetch(url, "HEAD")
    if status in (403, 405):
        status, _ = fetch(url, "GET")
    return None if 200 <= status < 400 else f"HTTP {status}"


def check_all(ideas: list[Idea], fetch: Fetch, now: datetime) -> list[Problem]:
    problems: list[Problem] = []
    cache: dict[str, str | None] = {}
    for idea in ideas:
        for ref in idea.meta.get("references", []):
            target = ref.get("repo") or ref.get("url")
            if target not in cache:
                cache[target] = (
                    check_repo(target, fetch, now) if "repo" in ref else check_url(target, fetch)
                )
            if cache[target]:
                problems.append(Problem(idea.slug, target, str(cache[target])))
    return problems


def report(problems: list[Problem]) -> str:
    if not problems:
        return "All references are fine.\n"
    lines = ["Broken or stale references:", ""]
    lines += [f"- `{p.ref}` in `{p.slug}`: {p.reason}" for p in problems]
    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    try:
        problems = check_all(load_ideas(), http_fetch, datetime.now(UTC))
    except RateLimitedError as exc:
        print(f"rate limited or offline ({exc}); no entry was marked broken", file=sys.stderr)
        return 3
    text = report(problems)
    print(text, end="")
    if "--report" in argv:
        with open(argv[argv.index("--report") + 1], "w", encoding="utf-8") as handle:
            handle.write(text)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
