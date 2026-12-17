"""Gera stats.svg, langs.svg e heatmap.svg com dados reais da API do GitHub.

Precisa de GH_TOKEN (o GITHUB_TOKEN do Actions basta para dados públicos;
um token pessoal com read:user inclui as contribuições privadas).
"""

import json
import os
import urllib.request
from collections import Counter
from datetime import date
from pathlib import Path

from theme import (BLUE, BORDER, CARD, CYAN, DIM, MONO, MUTED, SANS, TEXT, AMBER, GREEN,
                   esc, frame, svg)

OUT = Path(__file__).parent
USER = os.environ.get("GH_USER", "lucasvieirapcr")
TOKEN = os.environ["GH_TOKEN"]

QUERY = """
query($login: String!) {
  user(login: $login) {
    createdAt
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
"""

IGNORE = {"HTML", "CSS", "SCSS", "Less", "Makefile", "Dockerfile", "Shell", "Batchfile", "PowerShell"}
MONTHS = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
RAMP = ["#161f3b", "#22307a", "#3343c4", "#5b6cff", "#22c3e6"]


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as resp:
        data = json.load(resp)
    if "errors" in data:
        raise SystemExit(data["errors"])
    return data["data"]["user"]


def stats_card(user):
    cc = user["contributionsCollection"]
    repos = user["repositories"]
    active = sum(1 for wk in cc["contributionCalendar"]["weeks"] for d in wk["contributionDays"] if d["contributionCount"])
    tiles = [
        (cc["contributionCalendar"]["totalContributions"], "contribuições", "nos últimos 12 meses", BLUE),
        (cc["totalCommitContributions"], "commits", "nos últimos 12 meses", CYAN),
        (repos["totalCount"], "repositórios", "próprios, sem forks", GREEN),
        (active, "dias ativos", "com alguma contribuição", AMBER),
    ]
    w, h, tw, gap = 880, 150, 205, 13
    parts = []
    for i, (num, label, sub, color) in enumerate(tiles):
        x = 1 + i * (tw + gap)
        shown = f"{num:,}".replace(",", ".")
        parts.append(
            f'<rect x="{x}" y="1" width="{tw}" height="{h - 2}" rx="12" fill="{CARD}" stroke="{BORDER}"/>'
            f'<rect x="{x}" y="1" width="{tw}" height="4" rx="2" fill="{color}"/>'
            f'<text x="{x + 20}" y="66" font-family="{SANS}" font-weight="800" font-size="38" fill="{TEXT}">{shown}</text>'
            f'<text x="{x + 20}" y="96" font-family="{MONO}" font-size="13" fill="{color}" letter-spacing="1.2">{esc(label.upper())}</text>'
            f'<text x="{x + 20}" y="122" font-family="{SANS}" font-size="13.5" fill="{MUTED}">{esc(sub)}</text>'
        )
    title = ", ".join(f"{n} {l}" for n, l, _, _ in tiles)
    return svg(w, h, "\n".join(parts), "Estatísticas do GitHub: " + title)


def langs_card(user):
    sizes, colors = Counter(), {}
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name in IGNORE:
                continue
            sizes[name] += edge["size"]
            colors[name] = edge["node"]["color"] or DIM
    top = sizes.most_common(6)
    total = sum(s for _, s in top) or 1
    w, h = 880, 168
    parts = [frame(w, h, 14),
             f'<text x="32" y="40" font-family="{MONO}" font-size="13" font-weight="700" fill="{BLUE}" letter-spacing="2">LINGUAGENS MAIS USADAS</text>',
             f'<text x="{w - 32}" y="40" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}">por volume de código nos repositórios</text>',
             f'<clipPath id="bar"><rect x="32" y="58" width="{w - 64}" height="12" rx="6"/></clipPath>',
             f'<rect x="32" y="58" width="{w - 64}" height="12" rx="6" fill="{BORDER}"/>']
    x = 32.0
    seg = []
    for name, size in top:
        bw = (w - 64) * size / total
        seg.append(f'<rect x="{x:.1f}" y="58" width="{bw:.1f}" height="12" fill="{colors[name]}"/>')
        x += bw
    parts.append(f'<g clip-path="url(#bar)">{"".join(seg)}</g>')
    for i, (name, size) in enumerate(top):
        col, row = i % 3, i // 3
        lx, ly = 32 + col * 280, 108 + row * 32
        parts.append(
            f'<circle cx="{lx + 6}" cy="{ly - 5}" r="6" fill="{colors[name]}"/>'
            f'<text x="{lx + 20}" y="{ly}" font-family="{SANS}" font-size="15" font-weight="600" fill="{TEXT}">{esc(name)}</text>'
            f'<text x="{lx + 220}" y="{ly}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{MUTED}">{100 * size / total:.1f}%</text>'
        )
    title = ", ".join(f"{n} {100 * s / total:.1f}%" for n, s in top)
    return svg(w, h, "\n".join(parts), "Linguagens mais usadas: " + title)


def heatmap_card(user):
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"]
    peak = max((d["contributionCount"] for wk in weeks for d in wk["contributionDays"]), default=0) or 1
    cell, gap = 13, 3
    ox, oy = 62, 62
    w = ox + len(weeks) * (cell + gap) + 30
    h = oy + 7 * (cell + gap) + 52
    parts = [frame(w, h, 14),
             f'<text x="24" y="34" font-family="{MONO}" font-size="13" font-weight="700" fill="{BLUE}" letter-spacing="2">CONTRIBUIÇÕES NO ÚLTIMO ANO</text>',
             f'<text x="{w - 24}" y="34" text-anchor="end" font-family="{MONO}" font-size="13" fill="{MUTED}">'
             f'<tspan fill="{TEXT}" font-weight="700">{cal["totalContributions"]}</tspan> contribuições</text>']
    last_month = None
    for wi, wk in enumerate(weeks):
        first = date.fromisoformat(wk["contributionDays"][0]["date"])
        if first.month != last_month and first.day <= 7:
            parts.append(f'<text x="{ox + wi * (cell + gap)}" y="{oy - 10}" font-family="{MONO}" font-size="11" fill="{MUTED}">{MONTHS[first.month - 1]}</text>')
            last_month = first.month
        for d in wk["contributionDays"]:
            wd = (date.fromisoformat(d["date"]).weekday() + 1) % 7
            n = d["contributionCount"]
            level = 0 if n == 0 else min(4, 1 + int(3 * n / peak))
            parts.append(f'<rect x="{ox + wi * (cell + gap)}" y="{oy + wd * (cell + gap)}" width="{cell}" height="{cell}" rx="3" fill="{RAMP[level]}"><title>{d["date"]}: {n}</title></rect>')
    for wd, label in ((1, "seg"), (3, "qua"), (5, "sex")):
        parts.append(f'<text x="24" y="{oy + wd * (cell + gap) + 10}" font-family="{MONO}" font-size="11" fill="{MUTED}">{label}</text>')
    lx = w - 24 - 5 * (cell + gap) - 40
    ly = h - 24
    parts.append(f'<text x="{lx - 8}" y="{ly + 10}" text-anchor="end" font-family="{MONO}" font-size="11" fill="{MUTED}">menos</text>')
    for i, c in enumerate(RAMP):
        parts.append(f'<rect x="{lx + i * (cell + gap)}" y="{ly}" width="{cell}" height="{cell}" rx="3" fill="{c}"/>')
    parts.append(f'<text x="{lx + 5 * (cell + gap) + 4}" y="{ly + 10}" font-family="{MONO}" font-size="11" fill="{MUTED}">mais</text>')
    return svg(w, h, "\n".join(parts), f"{cal['totalContributions']} contribuições no último ano")


def main():
    user = fetch()
    (OUT / "stats.svg").write_text(stats_card(user), encoding="utf-8")
    (OUT / "langs.svg").write_text(langs_card(user), encoding="utf-8")
    (OUT / "heatmap.svg").write_text(heatmap_card(user), encoding="utf-8")
    print("ok stats.svg langs.svg heatmap.svg")


if __name__ == "__main__":
    main()
