#!/usr/bin/env python3
"""Render assets/stats-{light,dark}.svg from the GitHub GraphQL API.

Runs in the `stats` workflow. Standard library only.

Env:
  GH_LOGIN     GitHub login (default: repo owner)
  STATS_TOKEN  optional read-only fine-grained PAT. With it, language totals
               include private repos (only aggregate byte counts are shown,
               never repo names). Falls back to GITHUB_TOKEN (public only).

  --sample FILE  render from a JSON file instead of calling the API (tests).
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
from palette import FONT, THEMES  # noqa: E402

ASSETS = Path(__file__).resolve().parent.parent / "assets"
QUERY = """
query($login: String!, $after: String) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar { totalContributions }
    }
    repositories(ownerAffiliations: OWNER, isFork: false, first: 100,
                 after: $after, orderBy: {field: PUSHED_AT, direction: DESC}) {
      pageInfo { hasNextPage endCursor }
      nodes {
        pushedAt
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
  }
}
"""
IGNORE = {"HTML", "CSS", "SCSS", "Dockerfile", "Shell", "Makefile", "Hack"}


def gql(token, variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {token}",
                 "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if "errors" in body:
        raise SystemExit(f"GraphQL error: {body['errors']}")
    return body["data"]["user"]


def fetch(login, token):
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=730)
    sizes, after, total = {}, None, None
    while True:
        user = gql(token, {"login": login, "after": after})
        total = user["contributionsCollection"]["contributionCalendar"]["totalContributions"]
        repos = user["repositories"]
        for node in repos["nodes"]:
            pushed = dt.datetime.fromisoformat(node["pushedAt"].replace("Z", "+00:00"))
            if pushed < cutoff:
                continue
            for e in node["languages"]["edges"]:
                name = e["node"]["name"]
                if name not in IGNORE:
                    sizes[name] = sizes.get(name, 0) + e["size"]
        if not repos["pageInfo"]["hasNextPage"]:
            break
        after = repos["pageInfo"]["endCursor"]
    grand = sum(sizes.values()) or 1
    top = sorted(sizes.items(), key=lambda kv: kv[1], reverse=True)[:4]
    return {"contributions": total,
            "languages": [[n, round(100 * s / grand)] for n, s in top],
            "updated": dt.date.today().isoformat()}


def render(t, data):
    w, h = 560, 214
    langs = data.get("languages") or []
    contrib = data.get("contributions")
    contrib_txt = f"{contrib:,}" if isinstance(contrib, int) else "—"
    summary = (f"{contrib_txt} contributions in the last 12 months. Top languages: "
               + (", ".join(f"{n} {p}%" for n, p in langs) or "pending first run"))
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
         f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">'
         f'<title id="t">GitHub activity</title><desc id="d">{escape(summary)}</desc>',
         f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{t["card"]}" '
         f'stroke="{t["border"]}" stroke-width="2"/>',
         f'<text x="32" y="44" font-family="{FONT}" font-size="34" font-weight="700" '
         f'fill="{t["plum"]}">{escape(contrib_txt)}</text>',
         f'<text x="32" y="70" font-family="{FONT}" font-size="17" fill="{t["muted"]}">'
         f'contributions · last 12 months</text>',
         f'<text x="32" y="106" font-family="{FONT}" font-size="17" fill="{t["muted"]}">'
         f'Top languages · last 24 months</text>']
    seg_cols = [t["plum"], t["teal"], t["text"], t["muted"]]
    x, bar_w = 32, w - 64
    if langs:
        total = sum(p for _, p in langs) or 1
        for i, (_, p) in enumerate(langs):
            seg = bar_w * p / total
            s.append(f'<rect aria-hidden="true" x="{x:.1f}" y="118" width="{max(seg-2,2):.1f}" '
                     f'height="12" rx="3" fill="{seg_cols[i]}"/>')
            x += seg
    else:
        s.append(f'<rect aria-hidden="true" x="32" y="118" width="{bar_w}" height="12" '
                 f'rx="3" fill="{t["border"]}"/>')
    for i, (name, pct) in enumerate(langs):
        cx, cy = 32 + (i % 2) * 250, 160 + (i // 2) * 30
        s.append(f'<rect aria-hidden="true" x="{cx}" y="{cy-12}" width="14" height="14" '
                 f'rx="3" fill="{seg_cols[i]}"/>')
        s.append(f'<text x="{cx+22}" y="{cy}" font-family="{FONT}" font-size="17" '
                 f'fill="{t["text"]}">{escape(name)} {pct}%</text>')
    if not langs:
        s.append(f'<text x="32" y="160" font-family="{FONT}" font-size="17" '
                 f'fill="{t["text"]}">Refreshes daily via GitHub Actions</text>')
    s.append("</svg>")
    return "".join(s)


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--sample":
        data = json.loads(Path(sys.argv[2]).read_text())
    else:
        token = os.environ.get("STATS_TOKEN") or os.environ["GITHUB_TOKEN"]
        login = os.environ.get("GH_LOGIN") or os.environ["GITHUB_REPOSITORY_OWNER"]
        data = fetch(login, token)
    for mode, t in THEMES.items():
        (ASSETS / f"stats-{mode}.svg").write_text(render(t, data) + "\n", encoding="utf-8")
    print(json.dumps(data))


if __name__ == "__main__":
    main()
