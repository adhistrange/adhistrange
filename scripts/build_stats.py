"""Draw the language panel from the GitHub API. Standard library only, no third-party card service.

Usage: python scripts/build_stats.py            (GITHUB_TOKEN is optional and only raises the rate limit)
"""
import json
import os
import pathlib
import urllib.request

USER = "adhistrange"
# Left out of the count so the numbers stay fair:
EXCLUDE = {
    "Full-stack-java-task-and-habit-manager",  # same code as task-habit-manager
    "PocketLora",                              # authorship to be confirmed
    USER,                                      # this repository
}
COLORS = {"Java": "#FCEE0A", "Python": "#00F0FF", "CSS": "#FF003C", "HTML": "#C04DFF"}
FALLBACK = ["#FF8A00", "#3DDC84", "#5B8CFF", "#A7A9B8"]
BG, LINE, TEXT, MUTED = "#08080C", "#33343F", "#F2F2F5", "#A7A9B8"
FONT = "Bahnschrift, 'DIN Alternate', 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"


def api(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-stats"}
    if os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request("https://api.github.com" + path, headers=headers), timeout=30) as r:
        return json.load(r)


def collect():
    totals, counted = {}, 0
    for repo in api(f"/users/{USER}/repos?per_page=100&type=owner"):
        if repo["fork"] or repo["private"] or repo["name"] in EXCLUDE:
            continue
        langs = api(f"/repos/{USER}/{repo['name']}/languages")
        counted += bool(langs)
        for name, size in langs.items():
            totals[name] = totals.get(name, 0) + size
    if not totals:
        raise SystemExit("No language data returned; keeping the existing panel.")
    return sorted(totals.items(), key=lambda kv: -kv[1]), counted


def draw(langs, counted, width, height, pad, fs, cols):
    total = sum(size for _, size in langs)
    top, spare = langs[:6], iter(FALLBACK)
    colors = [COLORS.get(name) or next(spare) for name, _ in top]
    label = ", ".join(f"{n} {s / total:.1%}" for n, s in top)
    noun = "repository" if counted == 1 else "repositories"
    note = f"Share of code by size, across {counted} public {noun}"
    bar_w, bar_y, bar_h = width - 2 * pad, pad + fs * 1.9, fs * 0.9
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{label}" font-family="{FONT}">',
        f'<path d="M1 1H{width - 27}L{width - 1} 27V{height - 1}H27L1 {height - 27}Z" fill="{BG}" stroke="{LINE}" stroke-width="2"/>',
        f'<text x="{pad}" y="{pad + fs * 0.75:.0f}" font-size="{fs}" fill="{MUTED}">{note}</text>',
        f'<clipPath id="c"><path d="M{pad} {bar_y:.1f}H{pad + bar_w}L{pad + bar_w - 12} {bar_y + bar_h:.1f}H{pad}Z"/></clipPath><g clip-path="url(#c)">',
    ]
    x = float(pad)
    for (_, size), color in zip(top, colors):
        w = bar_w * size / total
        o.append(f'<rect x="{x:.1f}" y="{bar_y:.1f}" width="{max(w - 3, 1):.1f}" height="{bar_h:.1f}" fill="{color}"/>')
        x += w
    o.append("</g>")
    for i, ((name, size), color) in enumerate(zip(top, colors)):
        cx = pad + (i % cols) * bar_w / cols
        cy = bar_y + bar_h + fs * 2 + (i // cols) * fs * 1.8
        o.append(f'<path d="M{cx + fs * 0.25:.1f} {cy - fs * 0.75:.1f}h{fs * 0.5:.1f}l{-fs * 0.25:.1f} {fs * 0.8:.1f}h{-fs * 0.5:.1f}Z" fill="{color}"/>')
        o.append(f'<text x="{cx + fs * 1.1:.1f}" y="{cy:.1f}" font-size="{fs * 1.1:.1f}" fill="{TEXT}">{name} <tspan fill="{MUTED}">{size / total:.1%}</tspan></text>')
    return "\n".join(o) + "\n</svg>\n"


if __name__ == "__main__":
    data, n = collect()
    (OUT / "languages.svg").write_text(draw(data, n, 1200, 190, 54, 20, 4), encoding="utf-8", newline="\n")
    (OUT / "languages-mobile.svg").write_text(draw(data, n, 720, 290, 48, 28, 2), encoding="utf-8", newline="\n")
    print(n, "repositories:", data)
