#!/usr/bin/env python3
"""Generate the static profile SVGs (header + project flow cards).

Usage: python3 scripts/build_svgs.py
Writes assets/<name>-light.svg and assets/<name>-dark.svg.
No dependencies beyond the standard library.
"""
from pathlib import Path
from xml.sax.saxutils import escape

from palette import FONT, THEMES

ASSETS = Path(__file__).resolve().parent.parent / "assets"

HEADER = {
    "name": "Lawrence Perez",
    "tagline": "AI engineer · Odoo developer · DevOps",
    "meta": "LLM agents · RAG · evals · Odoo 17–19 · n8n",
}

# Each flow card: 4 short steps, max ~42 characters so it reads at 375 px.
FLOWS = {
    "flow-ai-caller": [
        "Buyer queues RFQ calls in Odoo 19",
        "n8n dispatches the calls that are due",
        "Voice agent asks price, lead time, stock",
        "Transcript + quote land on the RFQ",
    ],
    "flow-stylist": [
        "Vision LLM turns a photo into a profile",
        "Six-term scorer ranks the whole catalogue",
        "LLM re-ranks the shortlist, explains why",
        "14-scenario eval suite gates CI",
    ],
    "flow-rag": [
        "Staff upload documents and videos",
        "Whisper transcribes; chunks → pgvector",
        "Local LLM drafts courses and quizzes",
        "RAG chat answers from company content",
    ],
    "flow-odoo-docker": [
        "One Dockerfile for every environment",
        "Dev: mounted source + devcontainer",
        "Test: isolated compose stack",
        "Prod: standalone image via OneDev CI",
    ],
}


def svg_open(w, h, title, desc):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">'
        f'<title id="t">{escape(title)}</title><desc id="d">{escape(desc)}</desc>'
    )


def header(t):
    w, h = 600, 190
    s = [svg_open(w, h, f"{HEADER['name']} — {HEADER['tagline']}", HEADER["meta"])]
    s.append(f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" '
             f'fill="{t["card"]}" stroke="{t["border"]}" stroke-width="2"/>')
    # decorative node chain: Odoo (plum) -> automation (teal) -> infra (teal)
    s.append(f'<g aria-hidden="true" stroke="{t["border"]}" stroke-width="3">'
             f'<line x1="498" y1="40" x2="562" y2="40"/></g>')
    for cx, col in ((498, t["plum"]), (530, t["teal"]), (562, t["teal"])):
        s.append(f'<circle aria-hidden="true" cx="{cx}" cy="40" r="8" fill="{col}"/>')
    s.append(f'<rect aria-hidden="true" x="36" y="38" width="48" height="6" rx="3" fill="{t["plum"]}"/>')
    s.append(f'<text x="36" y="96" font-family="{FONT}" font-size="42" '
             f'font-weight="700" fill="{t["text"]}">{escape(HEADER["name"])}</text>')
    s.append(f'<text x="36" y="134" font-family="{FONT}" font-size="23" '
             f'font-weight="600" fill="{t["plum"]}">{escape(HEADER["tagline"])}</text>')
    s.append(f'<text x="36" y="166" font-family="{FONT}" font-size="20" '
             f'fill="{t["muted"]}">{escape(HEADER["meta"])}</text>')
    s.append("</svg>")
    return "".join(s)


def flow(t, steps, title):
    w, gap, top = 560, 58, 36
    h = top * 2 + gap * (len(steps) - 1)
    s = [svg_open(w, h, title, " → ".join(steps))]
    s.append(f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" '
             f'fill="{t["card"]}" stroke="{t["border"]}" stroke-width="2"/>')
    s.append(f'<line aria-hidden="true" x1="44" y1="{top}" x2="44" '
             f'y2="{top + gap*(len(steps)-1)}" stroke="{t["border"]}" stroke-width="3"/>')
    for i, step in enumerate(steps):
        y = top + i * gap
        fill = t["plum"] if i == len(steps) - 1 else t["teal"]
        s.append(f'<circle cx="44" cy="{y}" r="17" fill="{fill}"/>')
        s.append(f'<text x="44" y="{y+6}" text-anchor="middle" font-family="{FONT}" '
                 f'font-size="17" font-weight="700" fill="{t["on_accent"]}">{i+1}</text>')
        s.append(f'<text x="78" y="{y+7}" font-family="{FONT}" font-size="20" '
                 f'fill="{t["text"]}">{escape(step)}</text>')
    s.append("</svg>")
    return "".join(s)


def main():
    ASSETS.mkdir(exist_ok=True)
    titles = {
        "flow-ai-caller": "How the Odoo AI supplier caller works",
        "flow-rag": "How the local RAG learning platform works",
        "flow-stylist": "How the AI stylist retrieves, ranks and is evaluated",
        "flow-odoo-docker": "How the Dockerized Odoo 19 setup is promoted",
    }
    for mode, t in THEMES.items():
        (ASSETS / f"header-{mode}.svg").write_text(header(t) + "\n", encoding="utf-8")
        for name, steps in FLOWS.items():
            (ASSETS / f"{name}-{mode}.svg").write_text(
                flow(t, steps, titles[name]) + "\n", encoding="utf-8")
    print("wrote", sorted(p.name for p in ASSETS.glob("*.svg")))


if __name__ == "__main__":
    main()
