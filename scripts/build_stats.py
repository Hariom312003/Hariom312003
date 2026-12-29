#!/usr/bin/env python3
"""Draw the activity card (contributions and languages) shown on the profile README.

In GitHub Actions the data is read live with GITHUB_TOKEN.
For a local run, pass a saved data file instead: python scripts/build_stats.py data.json
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

LOGIN = "Hariom312003"
# Languages are counted over the featured projects only, so copies do not count twice.
LANGUAGE_REPOS = ["AI_SQL_Analyst", "Agentic-AI-Traveller", "webpage-qa-rag-assistant", "audio-emotion-intent-llm"]
LEVELS = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}
OUT = Path(__file__).resolve().parent.parent / "assets"

# One night theme, matching the website and the other graphics on the profile.
THEME = {"surface": "#0d1326", "border": "#2a3558", "text": "#eaeefb", "muted": "#9aa5c7",
         "levels": ["#1a2342", "#5b4228", "#93622c", "#cb842f", "#ffb454"],
         "series": ["#338ced", "#e76624", "#00a888", "#d28e05"], "other": "#6c77a0"}
MOTION = ("<style>.week{animation:rise .5s ease-out backwards}@keyframes rise{from{transform:translateY(7px)}}"
          ".bar{animation:grow 1.4s cubic-bezier(.2,.7,.2,1) backwards}@keyframes grow{from{transform:scaleX(.02)}}"
          "@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>\n")


def api(url: str, payload: dict | None = None) -> dict:
    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode() if payload else None,
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Accept": "application/vnd.github+json"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def fetch() -> dict:
    query = """query($login: String!) { user(login: $login) {
      repositories(privacy: PUBLIC, ownerAffiliations: OWNER) { totalCount }
      contributionsCollection { contributionCalendar {
        totalContributions weeks { contributionDays { date contributionLevel } } } } } }"""
    result = api("https://api.github.com/graphql", {"query": query, "variables": {"login": LOGIN}})
    if "errors" in result:
        raise SystemExit(f"GitHub API error: {result['errors']}")
    user = result["data"]["user"]
    calendar = user["contributionsCollection"]["contributionCalendar"]
    languages: dict[str, int] = {}
    for repo in LANGUAGE_REPOS:
        for name, size in api(f"https://api.github.com/repos/{LOGIN}/{repo}/languages").items():
            languages[name] = languages.get(name, 0) + size
    return {
        "as_of": dt.date.today().isoformat(),
        "total": calendar["totalContributions"],
        "repos": user["repositories"]["totalCount"],
        "days": {d["date"]: LEVELS[d["contributionLevel"]]
                 for week in calendar["weeks"] for d in week["contributionDays"]},
        "languages": languages,
    }


def shares(languages: dict[str, int]) -> list[tuple[str, float]]:
    """Top four languages by size, the rest folded into Other."""
    total = sum(languages.values())
    ranked = sorted(languages.items(), key=lambda item: -item[1])
    top = [(name, 100 * size / total) for name, size in ranked[:4]]
    rest = 100 - sum(share for _, share in top)
    return top + ([("Other", rest)] if rest > 0.05 else [])


def render(data: dict, compact: bool = False) -> str:
    """One card. The compact one, for phones, splits the year into two rows."""
    theme = THEME
    as_of = dt.date.fromisoformat(data["as_of"])
    first = as_of - dt.timedelta(weeks=52)
    first -= dt.timedelta(days=(first.weekday() + 1) % 7)  # back to a Sunday
    width = 420 if compact else 840
    edge = 14 if compact else 24
    left, step = (42, 13.6) if compact else (60, 14)
    cell = 11
    out: list[str] = []

    def text(x, y, value, size=12, fill="muted", weight=400, anchor="start"):
        out.append(f'<text x="{x:g}" y="{y:g}" font-size="{size}" font-weight="{weight}" '
                   f'text-anchor="{anchor}" fill="{theme[fill]}">{value}</text>')

    def calendar(first_week: int, last_week: int, top: float) -> None:
        """Week columns first_week..last_week - 1, with month and weekday labels."""
        starts = []  # (column, date) where each month begins
        for week in range(first_week, last_week):
            out.append(f'<g class="week" style="animation-delay:{week * 0.02:.2f}s">')
            for weekday in range(7):
                day = first + dt.timedelta(weeks=week, days=weekday)
                if day > as_of:
                    break
                column = week - first_week
                if weekday == 0 and (not starts or day.month != starts[-1][1].month):
                    starts.append((column, day))
                level = data["days"].get(day.isoformat(), 0)
                out.append(f'<rect x="{left + column * step:g}" y="{top + weekday * step:g}" width="{cell}" '
                           f'height="{cell}" rx="2" fill="{theme["levels"][level]}"/>')
            out.append("</g>")
        columns = last_week - first_week
        for index, (column, month) in enumerate(starts):
            # Skip a label that would run into the next one, or off the right edge.
            following = starts[index + 1][0] if index + 1 < len(starts) else columns
            if following - column >= 2 and column < columns - 1:
                text(left + column * step, top - 7, f"{month:%b}", 11)
        for row, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
            text(edge, top + row * step + 9, label, 11)

    title = f'{data["total"]} contributions in the last year'
    detail = f'{data["repos"]} public repositories · as of {as_of.day} {as_of:%b %Y}'
    if compact:
        text(edge, 30, title, 17, "text", 600)
        text(edge, 50, detail)
        calendar(0, 26, 78)
        calendar(26, 53, 78 + 7 * step + 24)
        y = 78 + 14 * step + 24 + 14
    else:
        text(edge, 32, title, 15, "text", 600)
        text(width - edge, 32, detail, anchor="end")
        calendar(0, 53, 66)
        y = 66 + 7 * step + 14

    scale = width - edge - 32 - 5 * step  # x of the first legend square
    text(scale - 6, y, "Less", 11, anchor="end")
    for index, colour in enumerate(theme["levels"]):
        out.append(f'<rect x="{scale + index * step:g}" y="{y - 10:g}" width="{cell}" height="{cell}" rx="2" fill="{colour}"/>')
    text(scale + 5 * step + 4, y, "More", 11)

    y += 20
    out.append(f'<line x1="{edge}" y1="{y:g}" x2="{width - edge}" y2="{y:g}" stroke="{theme["border"]}"/>')
    text(edge, y + 26, "Languages in featured projects", 13, "text", 600)

    parts = shares(data["languages"])
    colours = [theme["other"] if name == "Other" else theme["series"][i] for i, (name, _) in enumerate(parts)]
    bar_y, bar = y + 38, width - 2 * edge
    out.append(f'<clipPath id="bar"><rect x="{edge}" y="{bar_y:g}" width="{bar}" height="10" rx="4"/></clipPath>')
    out.append(f'<g clip-path="url(#bar)"><g class="bar" style="transform-origin:{edge}px 0">')
    x = float(edge)
    for (_, share), colour in zip(parts, colours):
        segment = (bar - 2 * (len(parts) - 1)) * share / 100
        out.append(f'<rect x="{x:.1f}" y="{bar_y:g}" width="{segment:.1f}" height="10" fill="{colour}"/>')
        x += segment + 2
    out.append("</g></g>")
    x, line = float(edge), bar_y + 30
    for (name, share), colour in zip(parts, colours):
        label = f"{name} {share:.1f}%"
        if x + 16 + 7 * len(label) > width - edge:  # wrap the legend
            x, line = float(edge), line + 22
        out.append(f'<circle cx="{x + 5:g}" cy="{line:g}" r="5" fill="{colour}"/>')
        text(x + 16, line + 4, label, 12, "text")
        x += 16 + 7 * len(label) + 24

    height = round(line + 22)
    summary = ", ".join(f"{name} {share:.1f}%" for name, share in parts)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        'role="img" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Helvetica, Arial, sans-serif">\n'
        f'<title>GitHub activity of {LOGIN}</title>\n'
        f'<desc>{data["total"]} contributions in the last year. Languages in featured projects: {summary}.</desc>\n'
        + MOTION +
        f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="14" fill="{theme["surface"]}" '
        f'stroke="{theme["border"]}"/>\n' + "\n".join(out) + "\n</svg>\n"
    )


def main() -> None:
    data = json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv) > 1 else fetch()
    OUT.mkdir(exist_ok=True)
    (OUT / "activity.svg").write_text(render(data), encoding="utf-8")
    (OUT / "activity-compact.svg").write_text(render(data, compact=True), encoding="utf-8")
    print(f"Wrote activity cards: {data['total']} contributions, {len(data['languages'])} languages")


if __name__ == "__main__":
    main()
