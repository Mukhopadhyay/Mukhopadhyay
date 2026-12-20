"""Draws the map in the profile README: light and dark, wide and phone.

    uv run assets/draw_map.py

To add a project: name it in BUILT, list its tools in EDGES (and any new tool in
HUBS), then give each one an (x, y, label side) in WIDE and PHONE. The script
warns when a label leaves the frame or touches another one.

Text is drawn as outlines (Geist), so it looks the same on every machine.
"""

import argparse
import io
import urllib.request
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

GEIST = "https://cdn.jsdelivr.net/npm/geist@1.10.0/dist/fonts/geist-sans/Geist-{}.ttf"
FONTS = {}


def load_fonts(folder):
    for name in ("SemiBold", "Regular"):
        file = f"Geist-{name}.ttf"
        data = (
            Path(folder, file).read_bytes()
            if folder
            else urllib.request.urlopen(GEIST.format(name)).read()
        )
        FONTS[name] = TTFont(io.BytesIO(data))


def width(t, size, w):
    f = FONTS[w]
    cm = f.getBestCmap()
    hm = f["hmtx"]
    return sum(hm[cm[ord(c)]][0] for c in t) * size / f["head"].unitsPerEm


def outline(t, x, y, size, w):
    f = FONTS[w]
    cm = f.getBestCmap()
    hm = f["hmtx"]
    gs = f.getGlyphSet()
    s = size / f["head"].unitsPerEm
    out = []
    for c in t:
        g = cm[ord(c)]
        p = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        gs[g].draw(TransformPen(p, (s, 0, 0, -s, x, y)))
        out.append(p.getCommands())
        x += hm[g][0] * s
    return "".join(out)


THEMES = {
    "light": dict(
        ink="#1f2328", mute="#59636e", line="#c4cad1", hub="#8c959f", accent="#c8402b"
    ),
    "dark": dict(
        ink="#f0f6fc", mute="#9198a1", line="#3d444d", hub="#6e7681", accent="#ff7b61"
    ),
}

# built things: label, sub-label
BUILT = {
    "harness": ("Agent harness", "from scratch, building now"),
    "rag": ("Agentic RAG", "checks its own answers"),
    "sku": ("Onboarding agents", "16–20 hours saved a week"),
    "dispatch": ("Order dispatch", "30+ orders a minute"),
    "eta": ("Delivery ETAs", "75% more accurate"),
    "pyfake": ("pyfake", "Python library on PyPI"),
    "synapse": ("Synapse", "a map of LLM ideas"),
}
HUBS = {
    # models
    "llm": "LLMs",
    "pytorch": "PyTorch",
    "lora": "LoRA fine-tuning",
    "vllm": "vLLM",
    "tf": "TensorFlow",
    "sklearn": "scikit-learn",
    "mlflow": "MLflow",
    # agents and retrieval
    "langchain": "LangChain",
    "langgraph": "LangGraph",
    "qdrant": "Qdrant vector DB",
    "mcp": "MCP",
    "sandbox": "sandbox",
    "policy": "policies",
    "skills": "skills",
    "arte": "artifacts",
    # backend and system design
    "fastapi": "async FastAPI",
    "pydantic": "Pydantic",
    "celery": "Celery job queues",
    "batching": "real-time batching",
    "geocache": "geofence caching",
    "redis": "Redis",
    "pg": "PostgreSQL",
    "docker": "Docker",
    "k8s": "Kubernetes",
}
# A line to a project means the project uses that tool. A skill with no project
# here links to a related tool instead.
EDGES = (
    [("dispatch", h) for h in ("fastapi", "redis", "celery", "pg")]
    + [("dispatch", h) for h in ("batching", "docker")]
    + [("eta", h) for h in ("fastapi", "redis", "geocache", "tf", "mlflow")]
    + [("sku", h) for h in ("fastapi", "redis", "pg", "langchain", "llm")]
    + [("rag", h) for h in ("llm", "langchain", "langgraph", "qdrant")]
    + [("rag", h) for h in ("pytorch", "sklearn", "docker")]
    + [("pyfake", "pydantic"), ("synapse", "llm")]
    + [("harness", h) for h in ("llm", "sandbox", "policy", "skills", "arte")]
    + [("fastapi", "pydantic"), ("docker", "k8s"), ("pytorch", "lora")]
    + [("llm", "vllm"), ("llm", "mcp")]
)

# (x, y, label side)
WIDE = dict(
    size=(846, 496),
    fs=(16, 12.5, 12.5),
    r=8,
    pos=dict(
        eta=(214, 124, "l"),
        tf=(158, 40, "l"),
        mlflow=(232, 30, "r"),
        geocache=(308, 74, "r"),
        fastapi=(300, 194, "tr"),
        redis=(356, 292, "r"),
        pyfake=(80, 224, "b"),
        pydantic=(204, 216, "b"),
        dispatch=(246, 370, "l"),
        celery=(180, 308, "l"),
        batching=(164, 440, "b"),
        pg=(424, 360, "r"),
        docker=(392, 446, "b"),
        k8s=(484, 468, "r"),
        sku=(490, 222, "t"),
        langchain=(528, 322, "l"),
        llm=(596, 232, "r"),
        vllm=(566, 114, "l"),
        mcp=(562, 292, "b"),
        harness=(664, 114, "r"),
        sandbox=(584, 52, "l"),
        policy=(668, 26, "r"),
        skills=(760, 44, "r"),
        arte=(752, 178, "r"),
        synapse=(702, 278, "r"),
        rag=(628, 388, "r"),
        qdrant=(684, 334, "r"),
        langgraph=(528, 374, "b"),
        sklearn=(604, 464, "b"),
        pytorch=(694, 440, "b"),
        lora=(786, 462, "b"),
    ),
)
PHONE = dict(
    size=(400, 724),
    fs=(17, 13.5, 13.5),
    r=8,
    pos=dict(
        harness=(265, 125, "b"),
        sandbox=(357, 133, "t"),
        policy=(315, 84, "r"),
        skills=(221, 63, "l"),
        arte=(277, 41, "t"),
        synapse=(158, 63, "t"),
        llm=(151, 150, "l"),
        vllm=(103, 94, "l"),
        mcp=(204, 114, "t"),
        rag=(217, 274, "r"),
        qdrant=(210, 200, "r"),
        langgraph=(134, 285, "b"),
        langchain=(147, 348, "l"),
        pytorch=(127, 236, "l"),
        lora=(80, 309, "b"),
        sklearn=(253, 226, "r"),
        docker=(272, 386, "l"),
        k8s=(335, 359, "t"),
        sku=(197, 393, "l"),
        pyfake=(74, 481, "t"),
        pydantic=(82, 546, "l"),
        fastapi=(174, 520, "tl"),
        redis=(237, 465, "l"),
        pg=(279, 456, "r"),
        dispatch=(250, 519, "r"),
        celery=(272, 579, "r"),
        batching=(228, 602, "r"),
        eta=(194, 637, "r"),
        tf=(236, 697, "r"),
        mlflow=(160, 692, "b"),
        geocache=(110, 632, "b"),
    ),
)


def label(key, L):
    """returns (paths, bbox) for a node's label"""
    x, y, side = L["pos"][key]
    big, small, hub = L["fs"]
    if key in BUILT:
        rows = [
            (BUILT[key][0], big, "SemiBold", "ink"),
            (BUILT[key][1], small, "Regular", "mute"),
        ]
        off = L["r"] + 9
        if key == "harness":
            off += 5
    else:
        rows = [(HUBS[key], hub, "Regular", "mute")]
        off = 9
    w = max(width(t, s, f) for t, s, f, _ in rows)
    lh = [s * 1.3 for _, s, _, _ in rows]
    h = sum(lh)
    if side == "r":
        x0, y0 = x + off, y - h / 2
    elif side == "l":
        x0, y0 = x - off - w, y - h / 2
    elif side == "t":
        x0, y0 = x - w / 2, y - off - h + 3
    elif side == "tr":
        x0, y0 = x - 2, y - off - h + 4
    elif side == "tl":
        x0, y0 = x + 2 - w, y - off - h + 4
    else:
        x0, y0 = x - w / 2, y + off - 2
    out = []
    cy = y0
    for (t, s, f, c), l in zip(rows, lh):
        tw = width(t, s, f)
        tx = x0 + (w - tw if side == "l" else (w - tw) / 2 if side in ("t", "b") else 0)
        out.append((outline(t, tx, cy + l * 0.76, s, f), c))
        cy += l
    return out, (x0, y0, w, h)


def draw(L, theme, path, title):
    T = THEMES[theme]
    W, H = L["size"]
    P = L["pos"]
    hot = {"harness"}
    labs = {k: label(k, L) for k in P}
    for k, (_, b) in labs.items():
        if b[0] < 2 or b[1] < 0 or b[0] + b[2] > W - 2 or b[1] + b[3] > H:
            print("out of frame:", path.name, k, [round(v) for v in b])
    ks = list(labs)
    for i, a in enumerate(ks):
        for b in ks[i + 1 :]:
            A, B = labs[a][1], labs[b][1]
            if (
                A[0] < B[0] + B[2]
                and B[0] < A[0] + A[2]
                and A[1] < B[1] + B[3]
                and B[1] < A[1] + A[3]
            ):
                print("labels touch:", path.name, a, b)
    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{title}"><title>{title}</title>'
    ]
    s.append(
        "<style>@media (prefers-reduced-motion:no-preference){"
        ".e path{stroke-dasharray:1;animation:d 1.1s cubic-bezier(.22,1,.36,1) backwards}"
        ".p{animation:p 3.2s ease-out 1.6s infinite;transform-box:fill-box;transform-origin:center}}"
        "@keyframes d{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}"
        "@keyframes p{0%{transform:scale(.7);opacity:.7}70%,100%{transform:scale(2);opacity:0}}</style>"
    )
    cut = "".join(
        f'<rect x="{b[0] - 4:.1f}" y="{b[1] - 1:.1f}" width="{b[2] + 8:.1f}" height="{b[3] + 2:.1f}" rx="4"/>'
        for _, b in labs.values()
    )
    cut += "".join(
        f'<circle cx="{x}" cy="{y}" r="{(L["r"] + (9 if k in hot else 4)) if k in BUILT else 6.5}"/>'
        for k, (x, y, _) in P.items()
    )
    s.append(
        f'<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#fff"/><g fill="#000">{cut}</g></mask>'
    )
    # a faint copy of every line is always there, so the map reads even before (or without) the draw-in
    lines = [(a, b) for a, b in EDGES if a in P and b in P]
    for cls, extra in (("", ' opacity=".5"'), (' class="e"', "")):
        s.append(f'<g{cls}{extra} fill="none" stroke-width="1.25" mask="url(#m)">')
        for i, (a, b) in enumerate(lines):
            (x1, y1, _), (x2, y2, _) = P[a], P[b]
            c = T["accent"] if a in hot else T["line"]
            dly = f' style="animation-delay:{i * 0.03:.2f}s"' if cls else ""
            s.append(
                f'<path pathLength="1" stroke="{c}"{dly} d="M{x1} {y1}L{x2} {y2}"/>'
            )
        s.append("</g>")
    for k, (x, y, _) in P.items():
        if k in hot:
            s.append(
                f'<circle class="p" cx="{x}" cy="{y}" r="{L["r"]}" fill="none" stroke="{T["accent"]}" stroke-width="1.5" opacity="0"/>'
                f'<circle cx="{x}" cy="{y}" r="{L["r"] + 5}" fill="none" stroke="{T["accent"]}" stroke-width="1.5"/>'
                f'<circle cx="{x}" cy="{y}" r="{L["r"]}" fill="{T["accent"]}"/>'
            )
        elif k in BUILT:
            s.append(f'<circle cx="{x}" cy="{y}" r="{L["r"]}" fill="{T["ink"]}"/>')
        else:
            near = any(a in hot and b == k for a, b in EDGES) and k != "llm"
            s.append(
                f'<circle cx="{x}" cy="{y}" r="3.5" fill="{T["accent"] if near else T["hub"]}"/>'
            )
    by = {}
    for paths, _ in labs.values():
        for d, c in paths:
            by.setdefault(c, []).append(d)
    for c, ds in by.items():
        s.append(f'<path fill="{T[c]}" d="{"".join(ds)}"/>')
    s.append("</svg>")
    path.write_text("\n".join(s), encoding="utf-8")


if __name__ == "__main__":
    args = argparse.ArgumentParser(description="Draw the README map")
    args.add_argument(
        "--fonts",
        help="folder with Geist-SemiBold.ttf and Geist-Regular.ttf (default: download)",
    )
    load_fonts(args.parse_args().fonts)
    here = Path(__file__).parent
    title = "Map of what Pranesh has built and what each piece is built with"
    for theme in THEMES:
        draw(WIDE, theme, here / f"map-{theme}.svg", title)
        draw(PHONE, theme, here / f"map-{theme}-phone.svg", title)
