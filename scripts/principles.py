"""Generate principles.svg: the "How I build" card, styled like terminal.svg.

Edit PRINCIPLES below, then run:  python scripts/principles.py
"""

from pathlib import Path
from xml.sax.saxutils import escape

PRINCIPLES = [
    ("AI reads and writes. Code handles anything that must be exactly right.",
     "Prices, totals and safety rules never come from a model."),
    ("Measure before shipping.",
     "Every AI feature gets an eval set, with separate gates for the failures that matter."),
    ("Plan for failure.",
     "Timeouts, clean errors, and no private data in logs."),
    ("Write it down.",
     "Design docs, decision records and honest known-limitations in every README."),
]

W = 840
PAD = 28
TOP = 78
BLOCK = 50
H = TOP + BLOCK * len(PRINCIPLES) - 6
C = {"bg": "#0d1117", "bar": "#161b22", "border": "#30363d", "text": "#e6edf3",
     "dim": "#8b949e", "accent": "#58a6ff", "green": "#3fb950"}


def text(x, y, s, colour, weight="400"):
    return (f'<text x="{x}" y="{y}" fill="{C[colour]}" font-weight="{weight}">'
            f"{escape(s)}</text>")


def build() -> str:
    rows = []
    for i, (title, detail) in enumerate(PRINCIPLES):
        y = TOP + i * BLOCK
        delay = 0.3 + i * 0.35
        rows.append(f'<g class="r" style="animation-delay:{delay:.2f}s">'
                    + text(PAD, y, f"0{i + 1}", "accent", "700")
                    + text(PAD + 40, y, title, "text", "700")
                    + text(PAD + 40, y + 20, detail, "dim")
                    + "</g>")
    style = (
        "text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace;"
        "font-size:14px;white-space:pre}"
        ".r{opacity:0;animation:in .5s ease-out forwards}"
        "@keyframes in{from{opacity:0;transform:translateX(-8px)}to{opacity:1;transform:none}}"
        "@media (prefers-reduced-motion:reduce){.r{animation:none;opacity:1}}"
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="How I build: {escape('; '.join(t for t, _ in PRINCIPLES))}">
<style>{style}</style>
<defs><clipPath id="w"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="10"/></clipPath></defs>
<g clip-path="url(#w)">
<rect width="{W}" height="{H}" fill="{C["bg"]}"/>
<rect width="{W}" height="38" fill="{C["bar"]}"/>
<line x1="0" x2="{W}" y1="38" y2="38" stroke="{C["border"]}"/>
{text(PAD, 24, "how i build", "text", "700")}
<text x="{W - PAD}" y="24" fill="{C["dim"]}" text-anchor="end">cat ./PRINCIPLES</text>
{"".join(rows)}
</g>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="10" fill="none" stroke="{C["border"]}"/>
</svg>
"""


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "principles.svg"
    out.write_text(build(), encoding="utf-8")
    print(f"wrote {out}")
