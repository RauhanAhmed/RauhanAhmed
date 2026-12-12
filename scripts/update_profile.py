#!/usr/bin/env python3
"""Render the profile's live SVG assets from real GitHub data.

The script deliberately uses only the Python standard library so the GitHub
Action stays fast, deterministic, and dependency-free.

Data sources:
  * GraphQL  -> public commit contributions (YTD), public stars, public repos
  * REST     -> latest public push events + the tip commit for each push
  * REST     -> recent-repository fallback when the public event feed is quiet

If a source is temporarily unavailable the existing SVG is left untouched,
so the profile never regresses to placeholder data during an API outage.
"""

from __future__ import annotations

import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates"
ASSETS = ROOT / "assets"

USERNAME = "RauhanAhmed"
API_ROOT = "https://api.github.com"
GRAPHQL_URL = f"{API_ROOT}/graphql"
USER_AGENT = "RauhanAhmed-profile-readme-updater/1.0"
COMMIT_COUNT = 4
MAX_COMMIT_CHARS = 38
MAX_EVENT_LOOKUPS = 10

TOKEN = (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or "").strip()

CONTRIBUTIONS_QUERY = """
query ProfileContributions($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      totalCommitContributions
    }
  }
}
"""

REPOSITORIES_QUERY = """
query ProfileRepositories($login: String!, $cursor: String) {
  user(login: $login) {
    repositories(
      first: 100
      after: $cursor
      ownerAffiliations: OWNER
      isFork: false
      privacy: PUBLIC
    ) {
      totalCount
      nodes { stargazerCount }
      pageInfo { hasNextPage endCursor }
    }
  }
}
"""


def log(message: str) -> None:
    print(f"[profile] {message}", flush=True)


def _headers(extra: dict[str, str] | None = None) -> dict[str, str]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": USER_AGENT,
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    if extra:
        headers.update(extra)
    return headers


def fetch_json(
    url: str,
    *,
    data: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    timeout: int = 25,
) -> Any | None:
    """Small, dependency-free JSON client with graceful failure."""
    body = None
    request_headers = _headers(headers)
    if data is not None:
        body = json.dumps(data).encode("utf-8")
        request_headers["Content-Type"] = "application/json"

    request = urllib.request.Request(
        url,
        data=body,
        headers=request_headers,
        method="POST" if data is not None else "GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            payload = response.read().decode("utf-8")
            return json.loads(payload) if payload else None
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            detail = exc.read().decode("utf-8", "replace")[:320]
        except Exception:  # pragma: no cover - defensive
            pass
        log(f"HTTP {exc.code} from {url} {detail}".strip())
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        log(f"Request failed for {url}: {exc}")
    return None


def graphql(query: str, variables: dict[str, Any]) -> dict[str, Any] | None:
    response = fetch_json(
        GRAPHQL_URL,
        data={"query": query, "variables": variables},
    )
    if not isinstance(response, dict):
        return None
    if response.get("errors"):
        log(f"GraphQL returned errors: {str(response['errors'])[:320]}")
        return None
    data = response.get("data")
    return data if isinstance(data, dict) else None


def _iso_z(moment: datetime) -> str:
    return moment.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _fetch_commit_contributions() -> int | None:
    now = datetime.now(timezone.utc)
    start = now.replace(month=1, day=1, hour=0, minute=0, second=0, microsecond=0)
    data = graphql(
        CONTRIBUTIONS_QUERY,
        {"login": USERNAME, "from": _iso_z(start), "to": _iso_z(now)},
    )
    if not data:
        return None
    try:
        return int(data["user"]["contributionsCollection"]["totalCommitContributions"])
    except (KeyError, TypeError, ValueError):
        return None


def _fetch_stars_graphql() -> tuple[int, int] | None:
    stars = 0
    repos = 0
    cursor: str | None = None

    for _ in range(10):
        data = graphql(REPOSITORIES_QUERY, {"login": USERNAME, "cursor": cursor})
        if not data:
            return None
        try:
            connection = data["user"]["repositories"]
            nodes = connection.get("nodes") or []
            stars += sum(int(node.get("stargazerCount") or 0) for node in nodes)
            repos += len(nodes)
            page_info = connection.get("pageInfo") or {}
        except (KeyError, TypeError, ValueError):
            return None

        if not page_info.get("hasNextPage"):
            return stars, repos
        cursor = page_info.get("endCursor")
        if not cursor:
            return None

    return None


def _fetch_stars_rest() -> tuple[int, int] | None:
    stars = 0
    repos = 0
    for page in range(1, 11):
        data = fetch_json(
            f"{API_ROOT}/users/{USERNAME}/repos"
            f"?per_page=100&page={page}&type=owner&sort=updated"
        )
        if not isinstance(data, list):
            return None
        for repo in data:
            if repo.get("fork"):
                continue
            try:
                stars += int(repo.get("stargazers_count") or 0)
            except (TypeError, ValueError):
                continue
            repos += 1
        if len(data) < 100:
            return stars, repos
    return None


def _fetch_commit_contributions_rest() -> int | None:
    """Public-only fallback for environments without a GraphQL token."""
    year = datetime.now(timezone.utc).year
    query = urllib.parse.quote(f"author:{USERNAME} author-date:>={year}-01-01")
    data = fetch_json(f"{API_ROOT}/search/commits?q={query}&per_page=1")
    if isinstance(data, dict) and isinstance(data.get("total_count"), int):
        return int(data["total_count"])
    return None


def fetch_stats() -> dict[str, int] | None:
    commits = _fetch_commit_contributions()
    stars_result = _fetch_stars_graphql()

    if commits is None:
        commits = _fetch_commit_contributions_rest()
    if stars_result is None:
        stars_result = _fetch_stars_rest()

    if commits is None or stars_result is None:
        log(
            "Stats are incomplete "
            f"(commits={'ok' if commits is not None else 'missing'}, "
            f"stars={'ok' if stars_result is not None else 'missing'}); "
            "existing telemetry will be preserved."
        )
        return None

    stars, repos = stars_result
    log(f"Stats: {commits:,} commits YTD · {stars:,} stars · {repos} public repos")
    return {"commits": commits, "stars": stars, "repos": repos}


def _first_line(message: Any) -> str:
    if not message:
        return ""
    first = str(message).splitlines()[0]
    # XML 1.0 forbids most control characters; turn them into harmless spaces.
    first = "".join(char if char == "\t" or ord(char) >= 32 else " " for char in first)
    return re.sub(r"\s+", " ", first).strip()


def _format_commit(repo_full_name: str, message: Any) -> str:
    repo = (repo_full_name or USERNAME).split("/")[-1]
    subject = _first_line(message)
    text = f"{repo} · {subject}" if subject else f"{repo} · update"
    if len(text) > MAX_COMMIT_CHARS:
        text = text[: MAX_COMMIT_CHARS - 1].rstrip() + "…"
    return text


def _fetch_recent_repo_commits(seen: set[str]) -> tuple[list[str], bool]:
    """Fallback for quiet public event feeds: read the latest commit per repo."""
    repos = fetch_json(
        f"{API_ROOT}/users/{USERNAME}/repos"
        "?per_page=20&sort=pushed&direction=desc&type=owner"
    )
    if not isinstance(repos, list):
        return [], False

    commits: list[str] = []
    for repo in repos:
        if repo.get("fork"):
            continue
        full_name = repo.get("full_name")
        if not full_name:
            continue

        detail = fetch_json(f"{API_ROOT}/repos/{full_name}/commits?per_page=1")
        if not isinstance(detail, list) or not detail:
            continue
        message = (detail[0].get("commit") or {}).get("message")
        text = _format_commit(full_name, message)
        key = text.lower()
        if key in seen:
            continue
        seen.add(key)
        commits.append(text)
        if len(commits) >= COMMIT_COUNT:
            break

    return commits, True


def fetch_commits() -> list[str] | None:
    """Return four recent public commits, or None when the API is unreachable."""
    events = fetch_json(
        f"{API_ROOT}/users/{USERNAME}/events/public?per_page=100"
    )
    commits: list[str] = []
    seen: set[str] = set()

    if isinstance(events, list):
        lookups = 0
        for event in events:
            if event.get("type") != "PushEvent":
                continue
            payload = event.get("payload") or {}
            full_name = (event.get("repo") or {}).get("name") or ""
            head = payload.get("head")

            message = ""
            raw_commits = payload.get("commits")
            if isinstance(raw_commits, list) and raw_commits:
                message = raw_commits[-1].get("message", "")

            if not message and head and full_name and lookups < MAX_EVENT_LOOKUPS:
                lookups += 1
                detail = fetch_json(f"{API_ROOT}/repos/{full_name}/commits/{head}")
                if isinstance(detail, dict):
                    message = (detail.get("commit") or {}).get("message", "")

            if not message:
                branch = (payload.get("ref") or "refs/heads/main").split("/")[-1]
                message = f"push to {branch}"

            text = _format_commit(full_name, message)
            key = text.lower()
            if key in seen:
                continue
            seen.add(key)
            commits.append(text)
            if len(commits) >= COMMIT_COUNT:
                break

    repo_commits: list[str] = []
    repos_reachable = False
    if len(commits) < COMMIT_COUNT:
        repo_commits, repos_reachable = _fetch_recent_repo_commits(seen)
        commits.extend(repo_commits)

    if not commits:
        if not isinstance(events, list) and not repos_reachable:
            log("Commit feed unavailable; existing hero will be preserved.")
            return None
        commits = [
            "live-feed · awaiting next public push",
            "status · profile syncs every 6 hours",
            "open-source · releases on PyPI",
            "connect · rauhanahmed.in",
        ]

    log("Commit feed: " + " | ".join(commits[:COMMIT_COUNT]))
    return commits[:COMMIT_COUNT]


def render(template_name: str, output_name: str, values: dict[str, Any]) -> None:
    template_path = TEMPLATES / template_name
    template = template_path.read_text(encoding="utf-8")

    for key, value in values.items():
        replacement = html.escape(str(value), quote=True)
        template = template.replace("{{" + key + "}}", replacement)

    remaining = sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", template)))
    if remaining:
        raise RuntimeError(f"Unresolved placeholders in {template_name}: {remaining}")

    ET.fromstring(template)  # Hard guarantee: never publish malformed SVG.
    output_path = ASSETS / output_name
    output_path.write_text(template, encoding="utf-8")
    log(f"Rendered {output_path.relative_to(ROOT)}")


def main() -> int:
    ASSETS.mkdir(parents=True, exist_ok=True)
    updated = 0

    stats = fetch_stats()
    if stats is not None:
        render(
            "telemetry.template.svg",
            "telemetry.svg",
            {
                "TOTAL_COMMITS": f"{stats['commits']:,}",
                "TOTAL_STARS": f"{stats['stars']:,}",
                "TOTAL_REPOS": stats["repos"],
            },
        )
        updated += 1

    commits = fetch_commits()
    if commits is not None:
        stamp = datetime.now(timezone.utc).strftime("%d %b %H:%M").upper()
        render(
            "hero.template.svg",
            "hero.svg",
            {
                "COMMIT_1": commits[0],
                "COMMIT_2": commits[1],
                "COMMIT_3": commits[2],
                "COMMIT_4": commits[3],
                "UPDATED_AT": stamp,
            },
        )
        updated += 1

    if updated == 0:
        log("Nothing could be refreshed; exiting without touching assets.")
        return 1

    log(f"Profile assets refreshed ({updated}/2).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
