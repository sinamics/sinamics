#!/usr/bin/env python3
"""Generate the SVG banner and project cards used by README.gtpl.

Run:  python3 scripts/build_assets.py
Writes dark and light variants into assets/.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "dark": dict(bg="#0d1117", card="#161b22", border="#30363d", text="#e6edf3",
                 muted="#8b949e", grid="#21262d", chip="#21262d", chipText="#c9d1d9"),
    "light": dict(bg="#ffffff", card="#f6f8fa", border="#d0d7de", text="#1f2328",
                  muted="#59636e", grid="#eaeef2", chip="#ffffff", chipText="#1f2328"),
}
A1, A2 = "#22d3ee", "#a78bfa"  # cyan -> violet


def wrap(text, width):
    lines, cur = [], ""
    for w in text.split():
        if len(cur) + len(w) + (1 if cur else 0) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}" if cur else w
    if cur:
        lines.append(cur)
    return lines


def darken(hex_color, f=0.62):
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % (int(r * f), int(g * f), int(b * f))


def chips(items, x, y, t, size=13, pad=12, h=26, gap=8, font=MONO, char_w=None):
    char_w = char_w or size * 0.62
    out = []
    for it in items:
        w = int(len(it) * char_w + pad * 2)
        out.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{t["chip"]}" stroke="{t["border"]}"/>'
            f'<text x="{x + w/2}" y="{y + h/2 + size*0.36:.1f}" text-anchor="middle" font-family="{font}" '
            f'font-size="{size}" fill="{t["chipText"]}">{escape(it)}</text>')
        x += w + gap
    return "".join(out)


# ---------------------------------------------------------------- banner
def banner(mode):
    t = THEMES[mode]
    W, H = 1280, 340
    path = "M 860 270 C 930 150, 1010 300, 1070 190 S 1180 80, 1220 120"
    wps = [(860, 270), (968, 214), (1070, 190), (1150, 104), (1220, 120)]
    wp_svg = "".join(
        f'<circle cx="{x}" cy="{y}" r="11" fill="{t["bg"]}" stroke="url(#g)" stroke-width="2"/>'
        f'<text x="{x}" y="{y+4}" text-anchor="middle" font-family="{MONO}" font-size="11" '
        f'fill="{t["text"]}">{i+1}</text>' for i, (x, y) in enumerate(wps))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Bernt Christian Egeland">
<defs>
  <linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{A1}"/><stop offset="1" stop-color="{A2}"/></linearGradient>
  <radialGradient id="glow" cx="0.82" cy="0.45" r="0.5"><stop offset="0" stop-color="{A2}" stop-opacity="{0.22 if mode=='dark' else 0.12}"/><stop offset="1" stop-color="{A2}" stop-opacity="0"/></radialGradient>
  <radialGradient id="glow2" cx="0.1" cy="0.1" r="0.5"><stop offset="0" stop-color="{A1}" stop-opacity="{0.14 if mode=='dark' else 0.08}"/><stop offset="1" stop-color="{A1}" stop-opacity="0"/></radialGradient>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M 32 0 L 0 0 0 32" fill="none" stroke="{t["grid"]}" stroke-width="1"/></pattern>
  <linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0.15"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>
  <mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
  <clipPath id="clip"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="{t["bg"]}"/>
  <rect width="{W}" height="{H}" fill="url(#grid)" mask="url(#m)"/>
  <rect width="{W}" height="{H}" fill="url(#glow)"/>
  <rect width="{W}" height="{H}" fill="url(#glow2)"/>
  <rect width="{W}" height="4" fill="url(#g)"/>

  <text x="64" y="86" font-family="{MONO}" font-size="18" fill="{A1}">~/sinamics<tspan fill="{t["muted"]}"> $ whoami</tspan><tspan fill="{A1}">▍<animate attributeName="opacity" values="1;1;0;0" dur="1.1s" repeatCount="indefinite"/></tspan></text>
  <text x="62" y="152" font-family="{SANS}" font-size="54" font-weight="700" fill="{t["text"]}" letter-spacing="-1">Bernt Christian Egeland</text>
  <text x="64" y="196" font-family="{SANS}" font-size="22" fill="{t["muted"]}">Full-stack developer building open-source tools for</text>
  <text x="64" y="226" font-family="{SANS}" font-size="22" fill="{t["muted"]}">networks, drones and small businesses.</text>
  {chips(["TypeScript", "Rust", "Next.js", "ZeroTier", "ArduPilot / PX4", "Self-hosted"], 64, 260, t, size=14, h=30)}

  <!-- flight plan -->
  <path d="{path}" fill="none" stroke="url(#g)" stroke-width="2.5" stroke-dasharray="7 7" opacity="0.9">
    <animate attributeName="stroke-dashoffset" from="28" to="0" dur="1.2s" repeatCount="indefinite"/>
  </path>
  {wp_svg}
  <g>
    <animateMotion dur="9s" repeatCount="indefinite" rotate="auto" path="{path}"/>
    <g transform="translate(-14,-14)">
      <line x1="6" y1="6" x2="22" y2="22" stroke="{t["text"]}" stroke-width="2.5"/>
      <line x1="22" y1="6" x2="6" y2="22" stroke="{t["text"]}" stroke-width="2.5"/>
      <circle cx="6" cy="6" r="5" fill="none" stroke="{A1}" stroke-width="2"/>
      <circle cx="22" cy="6" r="5" fill="none" stroke="{A1}" stroke-width="2"/>
      <circle cx="6" cy="22" r="5" fill="none" stroke="{A2}" stroke-width="2"/>
      <circle cx="22" cy="22" r="5" fill="none" stroke="{A2}" stroke-width="2"/>
      <rect x="10" y="10" width="8" height="8" rx="2" fill="url(#g)"/>
    </g>
  </g>
  <text x="{W-60}" y="{H-36}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{t["muted"]}">egeland.io</text>
</g>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="{t["border"]}"/>
</svg>'''


# ---------------------------------------------------------------- icons (stroke, 32x32 box)
ICONS = {
    "drone": '<line x1="9" y1="9" x2="23" y2="23"/><line x1="23" y1="9" x2="9" y2="23"/>'
             '<circle cx="8" cy="8" r="5"/><circle cx="24" cy="8" r="5"/><circle cx="8" cy="24" r="5"/>'
             '<circle cx="24" cy="24" r="5"/><rect x="13" y="13" width="6" height="6" rx="1.5"/>',
    "network": '<circle cx="16" cy="6" r="3.5"/><circle cx="6" cy="25" r="3.5"/><circle cx="26" cy="25" r="3.5"/>'
               '<circle cx="16" cy="18" r="3"/><line x1="16" y1="9.5" x2="16" y2="15"/>'
               '<line x1="9" y1="23" x2="13.5" y2="19.5"/><line x1="23" y1="23" x2="18.5" y2="19.5"/>'
               '<line x1="9.5" y1="25" x2="22.5" y2="25"/>',
    "wrench": '<path d="M20.5 4.5a7 7 0 0 0-7 9.3L4.8 22.5a2.6 2.6 0 0 0 3.7 3.7l8.7-8.7a7 7 0 0 0 9.3-7l-4.2 4.2-3.9-1-1-3.9z"/>',
    "signal": '<circle cx="16" cy="20" r="2.5"/><line x1="16" y1="22.5" x2="16" y2="29"/>'
              '<path d="M10.5 14.5a7.8 7.8 0 0 0 0 11"/><path d="M21.5 14.5a7.8 7.8 0 0 1 0 11"/>'
              '<path d="M6.5 10.5a13.5 13.5 0 0 0 0 19"/><path d="M25.5 10.5a13.5 13.5 0 0 1 0 19"/>',
    "capture": '<path d="M4 11V4h7"/><path d="M21 4h7v7"/><path d="M28 21v7h-7"/><path d="M11 28H4v-7"/>'
               '<circle cx="16" cy="16" r="5"/><circle cx="16" cy="16" r="1.2" fill="currentColor"/>',
    "mail": '<rect x="3" y="7" width="26" height="18" rx="3"/><path d="M4 9l12 9 12-9"/>',
}

PROJECTS = [
    dict(slug="mavcraft", name="MavCraft", where="uavmatrix/mavcraft", icon="drone", accent="#22d3ee",
         desc="Rust ground control station for ArduPilot and PX4: HUD, mission planning, live video and swarm control.",
         tags=["Rust", "Desktop", "MAVLink"]),
    dict(slug="ztnet", name="ZTNET", where="sinamics/ztnet", icon="network", accent="#34d399",
         desc="ZeroTier web UI for private controllers, with multi-user and organization support.",
         tags=["Next.js", "TypeScript", "ZeroTier"]),
    dict(slug="torqvoice", name="TorqVoice", where="Torqvoice/torqvoice", icon="wrench", accent="#fb923c",
         desc="Self-hosted workshop management for automotive service businesses: customers, vehicles, quotes and invoicing.",
         tags=["Self-hosted", "TypeScript"]),
    dict(slug="uavmatrix", name="UAVmatrix", where="uavmatrix.com", icon="signal", accent="#60a5fa",
         desc="UAVcast-Pro brings 4G/5G LTE connectivity to drones using Raspberry Pi companion computers.",
         tags=["Raspberry Pi", "LTE", "PX4"]),
    dict(slug="snagkit", name="SnagKit", where="snagkit.io", icon="capture", accent="#f472b6",
         desc="Screenshots and screen recordings for developers and marketers, with full-page captures and an API.",
         tags=["SaaS", "API"]),
    dict(slug="futurepostman", name="FuturePostman", where="futurepostman.com", icon="mail", accent="#a78bfa",
         desc="Send emails and physical letters to the future, encrypted and delivered worldwide.",
         tags=["SaaS", "Encryption"]),
]


def card(p, mode):
    t = THEMES[mode]
    W, H = 600, 210
    a = p["accent"]
    lines = wrap(p["desc"], 54)
    assert len(lines) <= 2, f"{p['name']}: description must fit two lines"
    ink = a if mode == "dark" else darken(a)
    desc = "".join(f'<text x="30" y="{122 + i*26}" font-family="{SANS}" font-size="18" fill="{t["muted"]}">{escape(l)}</text>'
                   for i, l in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(p["name"])}">
<defs>
  <linearGradient id="top" x1="0" x2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></linearGradient>
  <radialGradient id="glow" cx="1" cy="0" r="0.8"><stop offset="0" stop-color="{a}" stop-opacity="{0.16 if mode=='dark' else 0.10}"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>
  <clipPath id="c"><rect width="{W}" height="{H}" rx="14"/></clipPath>
</defs>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="{t["card"]}"/>
  <rect width="{W}" height="{H}" fill="url(#glow)"/>
  <rect width="{W}" height="3" fill="url(#top)"/>
  <rect x="30" y="30" width="56" height="56" rx="14" fill="{a}" fill-opacity="0.14" stroke="{a}" stroke-opacity="0.45"/>
  <g transform="translate(42,42)" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" color="{a}">{ICONS[p["icon"]]}</g>
  <text x="106" y="58" font-family="{SANS}" font-size="28" font-weight="700" fill="{t["text"]}">{escape(p["name"])}</text>
  <text x="106" y="82" font-family="{MONO}" font-size="15" fill="{ink}">{escape(p["where"])}</text>
  <text x="{W-30}" y="62" text-anchor="end" font-family="{SANS}" font-size="22" fill="{t["muted"]}">↗</text>
  {desc}
  {chips(p["tags"], 30, 170, t, size=14, h=28, pad=11)}
</g>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="{t["border"]}"/>
</svg>'''


def main():
    (OUT / "cards").mkdir(parents=True, exist_ok=True)
    for mode in THEMES:
        (OUT / f"banner-{mode}.svg").write_text(banner(mode))
        for p in PROJECTS:
            (OUT / "cards" / f"{p['slug']}-{mode}.svg").write_text(card(p, mode))
    print("wrote", sorted(str(x.relative_to(OUT)) for x in OUT.rglob("*.svg")))


if __name__ == "__main__":
    main()
