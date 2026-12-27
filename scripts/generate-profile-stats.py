#!/usr/bin/env python3
"""Generate self-hosted profile SVG cards from public GitHub account data.

Only public repositories owned by the configured user are queried. No private
repository data, secrets, or repository contents are read.
"""
from __future__ import annotations

import datetime as dt
import html
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_PROFILE_USERNAME", "akahn30")
API = "https://api.github.com"
OUT = Path("assets/stats")

COLORS = {
    "Python": "#3572A5",
    "JavaScript": "#F1E05A",
    "TypeScript": "#3178C6",
    "Rust": "#DEA584",
    "HTML": "#E34C26",
    "CSS": "#663399",
    "Shell": "#89E051",
    "PowerShell": "#012456",
    "C++": "#F34B7D",
    "C": "#555555",
    "C#": "#178600",
    "Java": "#B07219",
    "Go": "#00ADD8",
    "Jupyter Notebook": "#DA5B0B",
    "Vue": "#41B883",
    "Ruby": "#701516",
    "PHP": "#4F5D95",
    "Kotlin": "#A97BFF",
    "Swift": "#F05138",
    "Dart": "#00B4AB",
    "Lua": "#000080",
    "R": "#198CE7",
    "Makefile": "#427819",
    "Dockerfile": "#384D54",
    "HCL": "#844FBA",
}
FALLBACK_COLORS = ["#54EBCB", "#8B9EFF", "#F6C65B", "#FF8F87", "#7DD3FC", "#C4A1FF"]


def api_get(url: str, allow_missing: bool = False):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Clearcut-Labs-Profile-Stats",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        if allow_missing and exc.code == 404:
            return {}
        detail = exc.read().decode("utf-8", "replace")[:500]
        raise RuntimeError(f"GitHub API returned HTTP {exc.code} for {url}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Could not reach GitHub API: {exc}") from exc


def get_public_repositories() -> tuple[dict, list[dict]]:
    profile = api_get(f"{API}/users/{USERNAME}")
    repositories: list[dict] = []
    page = 1
    while True:
        batch = api_get(
            f"{API}/users/{USERNAME}/repos?type=owner&per_page=100&page={page}&sort=updated"
        )
        if not isinstance(batch, list):
            raise RuntimeError("GitHub returned an unexpected repository list.")
        repositories.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return profile, repositories


def collect_languages(repositories: list[dict]) -> tuple[dict[str, int], int]:
    totals: dict[str, int] = {}
    stars = 0
    for repository in repositories:
        if repository.get("private"):
            continue
        stars += int(repository.get("stargazers_count") or 0)
        if repository.get("fork"):
            continue
        languages_url = repository.get("languages_url")
        if not languages_url:
            continue
        language_sizes = api_get(languages_url, allow_missing=True)
        for name, size in language_sizes.items():
            totals[name] = totals.get(name, 0) + int(size)
    return totals, stars



def collect_contributions() -> dict[str, int]:
    """Read public profile contribution totals and streaks via GitHub GraphQL."""
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("GITHUB_TOKEN is required for contribution telemetry.")
    today = dt.datetime.now(dt.timezone.utc).date()
    start = today - dt.timedelta(days=365)
    query = """
    query($login: String!, $from: DateTime!, $to: DateTime!) {
      user(login: $login) {
        contributionsCollection(from: $from, to: $to) {
          totalCommitContributions
          contributionCalendar {
            totalContributions
            weeks { contributionDays { date contributionCount } }
          }
        }
      }
    }
    """
    payload = json.dumps({
        "query": query,
        "variables": {
            "login": USERNAME,
            "from": f"{start.isoformat()}T00:00:00Z",
            "to": f"{today.isoformat()}T23:59:59Z",
        },
    }).encode("utf-8")
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "User-Agent": "Clearcut-Labs-Profile-Stats",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:500]
        raise RuntimeError(f"GitHub GraphQL returned HTTP {exc.code}: {detail}") from exc
    if result.get("errors"):
        raise RuntimeError(f"GitHub GraphQL error: {result['errors'][0].get('message', 'unknown error')}")
    user = result.get("data", {}).get("user")
    if not user:
        raise RuntimeError(f"GitHub user {USERNAME} was not found in contribution telemetry.")
    collection = user["contributionsCollection"]
    calendar = collection["contributionCalendar"]
    days = {
        dt.date.fromisoformat(day["date"]): int(day["contributionCount"])
        for week in calendar["weeks"] for day in week["contributionDays"]
    }
    current = 0
    cursor = today
    while cursor in days and days[cursor] > 0:
        current += 1
        cursor -= dt.timedelta(days=1)
    if current == 0 and today in days and days[today] == 0:
        cursor = today - dt.timedelta(days=1)
        while cursor in days and days[cursor] > 0:
            current += 1
            cursor -= dt.timedelta(days=1)
    longest = run = 0
    for day in sorted(days):
        run = run + 1 if days[day] > 0 else 0
        longest = max(longest, run)
    search_commits = api_get(f"{API}/search/commits?q=author:{USERNAME}&per_page=1")
    return {
        "commits": int(search_commits.get("total_count") or 0),
        "commits_last_12_months": int(collection.get("totalCommitContributions") or 0),
        "contributions": int(calendar.get("totalContributions") or 0),
        "current_streak": current,
        "longest_streak": longest,
    }


def palette(theme: str) -> dict[str, str]:
    if theme == "light":
        return {
            "bg": "#F7FCFA",
            "surface": "#FFFFFF",
            "text": "#102A2D",
            "muted": "#56716B",
            "line": "#B6D9CF",
            "accent": "#0C8B79",
            "track": "#E1F0EB",
        }
    return {
        "bg": "#071219",
        "surface": "#0D2026",
        "text": "#F4FBF8",
        "muted": "#92AAA5",
        "line": "#285B52",
        "accent": "#72E8CE",
        "track": "#19383A",
    }


def svg_start(title: str, description: str, width: int, height: int, colors: dict[str, str]) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">'
        f'<title id="title">{html.escape(title)}</title>'
        f'<desc id="desc">{html.escape(description)}</desc>'
        f'<rect width="{width}" height="{height}" rx="18" fill="{colors["bg"]}"/>'
        f'<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="17" '
        f'fill="none" stroke="{colors["line"]}"/>'
    )


def render_stats(theme: str, public_repos: int, stars: int, followers: int, contributions: dict[str, int], updated: str) -> str:
    c = palette(theme)
    metrics = [
        ("PUBLIC REPOS", f"{public_repos:,}"),
        ("STARS", f"{stars:,}"),
        ("FOLLOWERS", f"{followers:,}"),
    ]
    parts = [svg_start(
        f"GitHub public stats for {USERNAME}",
        f"Public repository, star, and follower counts for {USERNAME}. Updated {updated}.",
        600, 188, c
    )]
    parts.append(
        f'<text x="24" y="36" fill="{c["accent"]}" font-family="Inter,Segoe UI,Arial,sans-serif" '
        f'font-size="12" font-weight="750" letter-spacing="2">GITHUB / PUBLIC SNAPSHOT</text>'
        f'<text x="576" y="36" text-anchor="end" fill="{c["muted"]}" '
        f'font-family="ui-monospace,Consolas,monospace" font-size="11">UPDATED {updated.upper()}</text>'
    )
    for index, (label, value) in enumerate(metrics):
        x = 24 + index * 184
        parts.append(
            f'<rect x="{x}" y="58" width="168" height="104" rx="12" '
            f'fill="{c["surface"]}" stroke="{c["line"]}"/>'
            f'<text x="{x+15}" y="88" fill="{c["muted"]}" '
            f'font-family="Inter,Segoe UI,Arial,sans-serif" font-size="10.5" '
            f'font-weight="700" letter-spacing="1.1">{label}</text>'
            f'<text x="{x+15}" y="139" fill="{c["text"]}" '
            f'font-family="Inter,Segoe UI,Arial,sans-serif" font-size="35" '
            f'font-weight="800">{value}</text>'
        )
    parts.append("</svg>")
    return "".join(parts)


def render_streak(theme: str, contributions: dict[str, int], updated: str) -> str:
    """Render the streak and commit metrics as three circular, theme-aware indicators."""
    c = palette(theme)
    metrics = [
        ("TOTAL COMMITS", f"{contributions['commits']:,}"),
        ("CURRENT STREAK", f"{contributions['current_streak']}d"),
        ("LONGEST STREAK", f"{contributions['longest_streak']}d"),
    ]
    centers = (110, 300, 490)
    parts = [svg_start(
        f"GitHub streak and commit activity for {USERNAME}",
        f"Total public commits, current contribution streak, and longest contribution streak. Updated {updated}.",
        600, 238, c
    )]
    parts.append(
        f'<text x="24" y="36" fill="{c["accent"]}" font-family="Inter,Segoe UI,Arial,sans-serif" '
        f'font-size="12" font-weight="750" letter-spacing="2">STREAK / COMMIT RHYTHM</text>'
        f'<text x="576" y="36" text-anchor="end" fill="{c["muted"]}" '
        f'font-family="ui-monospace,Consolas,monospace" font-size="11">UPDATED {updated.upper()}</text>'
    )
    for index, ((label, value), center_x) in enumerate(zip(metrics, centers)):
        ring_color = c["accent"] if index == 1 else c["line"]
        parts.append(
            f'<circle cx="{center_x}" cy="139" r="75" fill="{c["surface"]}" '
            f'stroke="{c["line"]}" stroke-width="1.2"/>'
            f'<circle cx="{center_x}" cy="139" r="65" fill="none" '
            f'stroke="{c["track"]}" stroke-width="3"/>'
            f'<circle cx="{center_x}" cy="139" r="65" fill="none" '
            f'stroke="{ring_color}" stroke-width="2.5" stroke-linecap="round" '
            f'stroke-dasharray="1.8 8.5" transform="rotate(-90 {center_x} 139)"/>'
            f'<circle cx="{center_x}" cy="74" r="3.5" fill="{c["accent"]}"/>'
            f'<text x="{center_x}" y="143" text-anchor="middle" fill="{c["text"]}" '
            f'font-family="Inter,Segoe UI,Arial,sans-serif" font-size="31" font-weight="800">'
            f'{html.escape(value)}</text>'
            f'<text x="{center_x}" y="170" text-anchor="middle" fill="{c["muted"]}" '
            f'font-family="Inter,Segoe UI,Arial,sans-serif" font-size="9.5" '
            f'font-weight="750" letter-spacing=".7">{label}</text>'
        )
    parts.append("</svg>")
    return "".join(parts)


def render_languages(theme: str, languages: dict[str, int], updated: str) -> str:
    c = palette(theme)
    ranked = sorted(languages.items(), key=lambda item: item[1], reverse=True)[:8]
    total_all = sum(languages.values())
    total_top = sum(value for _, value in ranked)
    parts = [svg_start(
        f"Top languages for {USERNAME}",
        f"Language usage totals across public non-fork repositories owned by {USERNAME}. Updated {updated}.",
        600, 254, c
    )]
    parts.append(
        f'<text x="24" y="36" fill="{c["accent"]}" font-family="Inter,Segoe UI,Arial,sans-serif" '
        f'font-size="12" font-weight="750" letter-spacing="2">LANGUAGE MIX / PUBLIC REPOSITORIES</text>'
        f'<text x="576" y="36" text-anchor="end" fill="{c["muted"]}" '
        f'font-family="ui-monospace,Consolas,monospace" font-size="11">UPDATED {updated.upper()}</text>'
    )
    if not ranked or total_top <= 0:
        parts.append(
            f'<text x="300" y="135" text-anchor="middle" fill="{c["muted"]}" '
            f'font-family="Inter,Segoe UI,Arial,sans-serif" font-size="15">'
            'No public language data is available yet.</text>'
        )
    else:
        bar_x, bar_y, bar_width, bar_height = 24, 61, 552, 13
        current_x = bar_x
        for index, (name, size) in enumerate(ranked):
            segment_width = bar_width * size / total_top
            color = COLORS.get(name, FALLBACK_COLORS[index % len(FALLBACK_COLORS)])
            parts.append(
                f'<rect x="{current_x:.2f}" y="{bar_y}" width="{segment_width:.2f}" '
                f'height="{bar_height}" fill="{color}"/>'
            )
            current_x += segment_width

        for index, (name, size) in enumerate(ranked):
            column = index // 4
            row = index % 4
            x = 26 + column * 280
            y = 111 + row * 32
            color = COLORS.get(name, FALLBACK_COLORS[index % len(FALLBACK_COLORS)])
            percent = size / total_all * 100 if total_all else 0
            bar_width = 104
            parts.append(
                f'<circle cx="{x+4}" cy="{y-4}" r="4" fill="{color}"/>'
                f'<text x="{x+15}" y="{y}" fill="{c["text"]}" '
                f'font-family="Inter,Segoe UI,Arial,sans-serif" font-size="12.5">'
                f'{html.escape(name[:18])}</text>'
                f'<rect x="{x+125}" y="{y-11}" width="{bar_width}" height="7" rx="3.5" fill="{c["track"]}"/>'
                f'<rect x="{x+125}" y="{y-11}" width="{bar_width*percent/100:.2f}" '
                f'height="7" rx="3.5" fill="{color}"/>'
                f'<text x="{x+240}" y="{y}" text-anchor="end" fill="{c["muted"]}" '
                f'font-family="ui-monospace,Consolas,monospace" font-size="11">{percent:.1f}%</text>'
            )
    parts.append("</svg>")
    return "".join(parts)


def main() -> None:
    profile, repositories = get_public_repositories()
    public_repositories = [repo for repo in repositories if not repo.get("private")]
    languages, stars = collect_languages(public_repositories)
    followers = int(profile.get("followers") or 0)
    contributions = collect_contributions()
    updated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")

    OUT.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        (OUT / f"github-{theme}.svg").write_text(
            render_stats(theme, len(public_repositories), stars, followers, contributions, updated),
            encoding="utf-8",
        )
        (OUT / f"languages-{theme}.svg").write_text(
            render_languages(theme, languages, updated),
            encoding="utf-8",
        )
        (OUT / f"streak-{theme}.svg").write_text(
            render_streak(theme, contributions, updated),
            encoding="utf-8",
        )
    (OUT / "profile-telemetry.json").write_text(
        json.dumps({
            "username": USERNAME,
            "updated": updated,
            "public_repositories": len(public_repositories),
            "stars": stars,
            "followers": followers,
            **contributions,
        }, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        f"Generated local profile cards for {USERNAME}: "
        f"{len(public_repositories)} public repositories, {stars} stars, "
        f"{followers} followers, {contributions['commits']} commits, "
        f"{contributions['current_streak']} day current streak, {len(languages)} languages."
    )


if __name__ == "__main__":
    main()
