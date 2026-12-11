"""Single source of truth for the profile palette (2 colours + neutral).

Every SVG in /assets is generated from these values, so a colour change is
one edit here followed by `python3 scripts/build_svgs.py`.
"""

FONT = ("-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', "
        "Helvetica, Arial, sans-serif")

THEMES = {
    "light": {
        "card": "#F6F8FA",    # neutral surface
        "border": "#D1D9E0",  # neutral line
        "text": "#1F2328",    # neutral ink
        "muted": "#59636E",   # neutral secondary ink
        "plum": "#714B67",    # colour 1 (Odoo plum)
        "teal": "#0A6E63",    # colour 2 (automation teal)
        "on_accent": "#FFFFFF",
    },
    "dark": {
        "card": "#161B22",
        "border": "#30363D",
        "text": "#E6EDF3",
        "muted": "#9198A1",
        "plum": "#D7A9CB",
        "teal": "#4FD1C1",
        "on_accent": "#161B22",
    },
}

# GitHub page backgrounds the cards sit on (used only for contrast checks).
PAGE = {"light": "#FFFFFF", "dark": "#0D1117"}
