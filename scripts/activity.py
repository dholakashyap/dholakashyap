"""Draws the last 90 days of public contributions as an animated SVG, one per GitHub theme.

Usage: GITHUB_TOKEN=... python scripts/activity.py LOGIN OUTPUT_FOLDER
"""

import json
import math
import os
import pathlib
import sys
import urllib.request
from datetime import date

QUERY = """query($login: String!) { user(login: $login) { contributionsCollection { contributionCalendar {
  weeks { contributionDays { date contributionCount weekday } } } } } }"""
THEMES = {
    "dark": {"ink": "#f0f6fc", "sub": "#9198a1", "empty": "#30363d", "low": "#3fb950", "high": "#ab7df8"},
    "light": {"ink": "#1f2328", "sub": "#59636e", "empty": "#d1d9e0", "low": "#2da44e", "high": "#8250df"},
}
DAYS, LEFT, BASE, TALL, WIDTH = 90, 26, 176, 116, 6


def calendar(login):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-activity"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.load(response)
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def draw(cal, theme):
    days = [day for week in cal["weeks"] for day in week["contributionDays"]][-DAYS:]
    total = sum(day["contributionCount"] for day in days)
    most = max(1, max(day["contributionCount"] for day in days))
    title = f"{total:,} contributions in the last {len(days)} days"
    step = (880 - 2 * LEFT - WIDTH) / (len(days) - 1)
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 206" width="880" height="206" role="img" aria-labelledby="t">',
        f'<title id="t">{title}</title>',
        "<style>",
        'text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans",Helvetica,Arial,sans-serif;font-size:13px;'
        f'fill:{theme["sub"]}}}.t{{font-size:18px;font-weight:600;fill:{theme["ink"]}}}',
        # Every bar breathes a little, one after another, so a wave runs through the days.
        ".b{transform-box:fill-box;transform-origin:50% 100%;animation:b 3.6s ease-in-out infinite}",
        "@keyframes b{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.8)}}",
        ".d{transform-box:fill-box;animation:d 3.6s ease-in-out infinite}",
        "@keyframes d{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}",
        "@media (prefers-reduced-motion:reduce){.b,.d{animation:none}}",
        "</style>",
        f'<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="{BASE}" x2="0" y2="{BASE - TALL}">'
        f'<stop offset=".15" stop-color="{theme["low"]}"/><stop offset=".85" stop-color="{theme["high"]}"/></linearGradient>',
        f'<text class="t" x="{LEFT}" y="24">{title}</text>',
    ]
    for i, day in enumerate(days):
        x, count, when = LEFT + i * step, day["contributionCount"], date.fromisoformat(day["date"])
        delay = f'style="animation-delay:{i * 0.05 - 3.6:.2f}s"'
        if when.day == 1:
            out.append(f'<text x="{x:.1f}" y="{BASE + 22}">{when:%b}</text>')
        if count:
            # A log scale, so that a quiet day is still seen next to a busy one.
            height = 14 + (TALL - 14) * math.log1p(count) / math.log1p(most)
            out.append(
                f'<rect class="b" fill="url(#g)" x="{x:.1f}" y="{BASE - height:.1f}" width="{WIDTH}" height="{height:.1f}" rx="3" {delay}/>'
            )
        else:
            out.append(f'<rect class="d" fill="{theme["empty"]}" x="{x:.1f}" y="{BASE - WIDTH}" width="{WIDTH}" height="{WIDTH}" rx="3" {delay}/>')
    out.append("</svg>\n")
    return "\n".join(out)


def main():
    login, folder = sys.argv[1], pathlib.Path(sys.argv[2])
    folder.mkdir(parents=True, exist_ok=True)
    cal = calendar(login)
    for name, theme in THEMES.items():
        (folder / f"activity-{name}.svg").write_text(draw(cal, theme), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
