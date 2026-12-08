#!/usr/bin/env python3
"""Ridge Survey flyer: generate the ridge-and-valley SVG, inline fonts, render PNG + PDF.

Usage: python3 -I make.py [--no-render]   (render needs the Bash sandbox off)
Outputs: build/ridge-survey.{html,png,pdf} and build/ridge-survey@2x.png
"""
import base64, math, os, pathlib, random, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent
FONTS_DIR = ROOT / "assets" / "fonts"
OUT = ROOT / "build"
HEADLESS = pathlib.Path.home() / "Library/Caches/ms-playwright/chromium_headless_shell-1234/chrome-headless-shell-mac-arm64/chrome-headless-shell"
W, H = 1080, 1350

# Palette
BG = "#0e1210"       # night ground, green in the black
BONE = "#efe8d8"     # paper
SMOKE = "#9aa39a"    # distance
GOLD = "#f2c230"     # the one metal (Army gold, warmed)

FONTS = [
    ("League Gothic", "LeagueGothic-Regular-static.woff2", "400", "normal"),
    ("Barlow Condensed", "BarlowCondensed-Medium.ttf", "500", "normal"),
    ("Barlow Condensed", "BarlowCondensed-SemiBold.ttf", "600", "normal"),
    ("Barlow Condensed", "BarlowCondensed-Bold.ttf", "700", "normal"),
    ("Plex Mono", "ibm-plex-mono-latin-400-normal.woff2", "400", "normal"),
    ("Plex Mono", "ibm-plex-mono-latin-500-normal.woff2", "500", "normal"),
    ("Instrument Serif", "instrument-serif-latin-400-italic.woff2", "400", "italic"),
]


def font_faces() -> str:
    out = []
    for fam, f, w, s in FONTS:
        p = FONTS_DIR / f
        mime, fmt = ("font/woff2", "woff2") if p.suffix == ".woff2" else ("font/ttf", "truetype")
        data = base64.b64encode(p.read_bytes()).decode()
        out.append(f"@font-face{{font-family:'{fam}';src:url(data:{mime};base64,{data}) format('{fmt}');"
                   f"font-weight:{w};font-style:{s};font-display:block}}")
    return "\n".join(out)


# ---------------------------------------------------------------- terrain
SUN = (706, 352, 116)          # cx, cy, r
GAP_X = 292                    # the water gap the river cuts through the near ridges

# base y, crest amplitude, hatch spacing, crest opacity, has water gap, label
LAYERS = [
    (428, 34, 4.4, 0.72, False, "A"),
    (488, 44, 4.2, 0.64, False, None),
    (552, 56, 4.0, 0.60, True,  "B"),
    (618, 74, 3.8, 0.56, True,  None),
    (690, 88, 3.6, 0.54, True,  "C"),
]


def make_profile(seed: int, base: float, amp: float, gap: bool, depth_to: float):
    rnd = random.Random(seed)
    # two or three long, level ridges per band, each ending in a steep nose
    segs, x = [], rnd.uniform(-260, -60)
    while x < W + 100:
        length = rnd.uniform(300, 560)
        segs.append((x, x + length, rnd.uniform(0.42, 1.0), rnd.uniform(46, 76), rnd.uniform(64, 120)))
        x += length - rnd.uniform(40, 160)
    swell = [(rnd.uniform(0.06, 0.12), rnd.uniform(2.0, 4.0), rnd.uniform(0, math.tau)) for _ in range(3)]
    gap_w = 30 + (base - 500) * 0.28   # nearer ridges open a wider gap

    def sig(z: float) -> float:
        return 1 / (1 + math.exp(-z))

    def f(x: float) -> float:
        t = x / W
        # smooth max, so overlapping ridges meet in a saddle rather than a crease
        h = math.log(sum(math.exp(14 * hh * sig((x - x0) / w0 * 4) * sig((x1 - x) / w1 * 4))
                         for x0, x1, hh, w0, w1 in segs)) / 14
        h += sum(a * math.sin(k * math.tau * t + p) for a, k, p in swell)
        v = base - amp * h
        if gap:
            d = (x - GAP_X) / gap_w
            notch = math.exp(-d * d * 1.6)          # rounded U notch: a river-cut water gap
            v = v + (depth_to - v) * notch
        return v
    return f


def polyline(pts) -> str:
    return " ".join(f"{x:.1f},{y:.2f}" for x, y in pts)


def terrain_svg() -> str:
    parts = []
    xs = [i * 3 for i in range(W // 3 + 1)]

    # sky: faint survey lines, warming toward the horizon
    sky = []
    y = 104.0
    while y < 470:
        t = (y - 104) / (470 - 104)
        op = 0.025 + 0.11 * t ** 2.2
        col = GOLD if t > 0.55 else BONE
        sky.append(f'<line x1="64" x2="{W-64}" y1="{y:.1f}" y2="{y:.1f}" stroke="{col}" stroke-opacity="{op:.3f}" stroke-width="0.7"/>')
        y += 7
    parts.append('<g id="sky">' + "".join(sky) + "</g>")

    # sun: halo rings, degree ticks, then a disk engraved from horizontal strokes
    cx, cy, r = SUN
    sun = []
    for i, rr in enumerate((r + 26, r + 52, r + 86)):
        sun.append(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="{GOLD}" stroke-opacity="{0.32 - i*0.08:.2f}" stroke-width="0.8"/>')
    for deg in range(0, 360, 5):
        a = math.radians(deg)
        r0 = r + 86
        r1 = r0 + (14 if deg % 45 == 0 else 7 if deg % 15 == 0 else 3.5)
        sun.append(f'<line x1="{cx + r0*math.cos(a):.1f}" y1="{cy + r0*math.sin(a):.1f}" x2="{cx + r1*math.cos(a):.1f}" '
                   f'y2="{cy + r1*math.sin(a):.1f}" stroke="{GOLD}" stroke-opacity="0.42" stroke-width="0.8"/>')
    sun.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BG}"/>')
    yy = cy - r + 1.5
    while yy < cy + r:
        dy = yy - cy
        half = math.sqrt(max(r * r - dy * dy, 0))
        # strokes thicken toward the lower limb: the disk reads as lit from above, set in metal
        sw = 1.25 + 0.9 * ((dy + r) / (2 * r))
        sun.append(f'<line x1="{cx-half:.1f}" x2="{cx+half:.1f}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="{GOLD}" stroke-width="{sw:.2f}"/>')
        yy += 3.4
    parts.append('<g id="sun">' + "".join(sun) + "</g>")

    # ridges, far to near; each occludes the last, then is engraved with contour strokes
    profiles = []
    for i, (base, amp, sp, op, gap, label) in enumerate(LAYERS):
        depth_to = base - 2
        f = make_profile(1700 + i * 31, base, amp, gap, depth_to)
        profiles.append(f)
        crest = [(x, f(x)) for x in xs]
        fill = f'<polygon points="{polyline(crest)} {W},{H} 0,{H}" fill="{BG}"/>'
        strokes = []
        n = int(72 / sp)
        for k in range(n):
            t = k / n
            decay = 1 - 0.75 * t                    # contours relax toward the valley floor
            o = op * (1 - t) ** 2.2
            if o < 0.012:
                break
            col = BONE if i < 3 else SMOKE if k else BONE
            pts = [(x, base + (f(x) - base) * decay + k * sp) for x in xs]
            sw = 1.35 if k == 0 else 0.75
            strokes.append(f'<polyline points="{polyline(pts)}" fill="none" stroke="{col}" stroke-opacity="{o if k else min(op*1.45,0.95):.3f}" stroke-width="{sw}"/>')
        parts.append(f'<g id="ridge{i}" clip-path="url(#frame)">{fill}{"".join(strokes)}</g>')

    # river: gold glints pooled at the floor of the nearest water gap
    f = profiles[-1]
    floor = f(GAP_X)
    glints = []
    for j in range(7):
        y = floor + 7 + j * 5.4
        half = 30 - j * 3.6 + (2 if j % 2 else 0)
        off = (-4, 3, -2, 5, -3, 2, 0)[j]
        glints.append(f'<line x1="{GAP_X - half + off:.1f}" x2="{GAP_X + half + off:.1f}" y1="{y:.1f}" y2="{y:.1f}" '
                      f'stroke="{GOLD}" stroke-opacity="{0.95 - j*0.11:.2f}" stroke-width="1.4" stroke-linecap="round"/>')
    parts.append('<g id="river">' + "".join(glints) + "</g>")

    # survey markers: lettered stations on three crests
    marks = []
    for i, (base, amp, sp, op, gap, label) in enumerate(LAYERS):
        if not label:
            continue
        px = {"A": 912, "B": 560, "C": 862}[label]
        py = profiles[i](px)
        marks.append(f'<line x1="{px}" x2="{px}" y1="{py - 30:.1f}" y2="{py - 4:.1f}" stroke="{GOLD}" stroke-width="0.9"/>'
                     f'<circle cx="{px}" cy="{py:.1f}" r="2.6" fill="{GOLD}"/>'
                     f'<circle cx="{px}" cy="{py - 42:.1f}" r="10" fill="{BG}" stroke="{GOLD}" stroke-width="0.9"/>'
                     f'<text x="{px}" y="{py - 38.2:.1f}" text-anchor="middle" class="stn">{label}</text>')
    parts.append('<g id="stations">' + "".join(marks) + "</g>")

    # the valley floor dissolves into the ground the words stand on
    parts.append(f'<rect x="0" y="716" width="{W}" height="72" fill="url(#floor)"/>')
    parts.append(f'<rect x="0" y="788" width="{W}" height="{H-788}" fill="{BG}"/>')

    defs = (f'<defs><clipPath id="frame"><rect x="64" y="0" width="{W-128}" height="{H}"/></clipPath>'
            f'<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{BG}" stop-opacity="1"/></linearGradient></defs>')
    return defs + f'<g clip-path="url(#frame)">{"".join(parts)}</g>'


def corner_marks() -> str:
    out = []
    for x, y in ((40, 40), (W - 40, 40), (40, H - 40), (W - 40, H - 40)):
        out.append(f'<line x1="{x-9}" x2="{x+9}" y1="{y}" y2="{y}" stroke="{BONE}" stroke-opacity=".5" stroke-width=".8"/>'
                   f'<line x1="{x}" x2="{x}" y1="{y-9}" y2="{y+9}" stroke="{BONE}" stroke-opacity=".5" stroke-width=".8"/>'
                   f'<circle cx="{x}" cy="{y}" r="4.5" fill="none" stroke="{BONE}" stroke-opacity=".5" stroke-width=".8"/>')
    # scale bar under the plate, right
    sx, sy = W - 64 - 192, 762
    seg = 45
    for i in range(4):
        out.append(f'<rect x="{sx + i*seg}" y="{sy}" width="{seg}" height="4" fill="{BONE if i % 2 == 0 else "none"}" '
                   f'fill-opacity=".7" stroke="{BONE}" stroke-opacity=".7" stroke-width=".7"/>')
    for i, lab in enumerate(("0", "1", "2", "3", "4 MI")):
        out.append(f'<text x="{sx + i*seg}" y="{sy + 17}" text-anchor="{"start" if i == 4 and False else "middle"}" class="tick">{lab}</text>')
    return "".join(out)


def keystone(x: float, y: float, s: float) -> str:
    # the keystone: wide crown, tapered flanks, stepped shoulders
    pts = [(0, 0), (1, 0), (0.94, 0.16), (0.98, 0.16), (0.84, 1), (0.16, 1), (0.02, 0.16), (0.06, 0.16)]
    p = " ".join(f"{x + px*s:.1f},{y + py*s*1.08:.1f}" for px, py in pts)
    return f'<polygon points="{p}" fill="none" stroke="{GOLD}" stroke-width="1.3" stroke-linejoin="miter"/>'


HTML = """<!doctype html><html><head><meta charset="utf-8"><title>Ridge Survey: PA Army National Guard</title>
<style>
{fonts}
@page {{ size: {W}px {H}px; margin: 0 }}
* {{ margin:0; padding:0; box-sizing:border-box }}
html,body {{ width:{W}px; height:{H}px; background:{BG}; overflow:hidden }}
.plate {{ position:relative; width:{W}px; height:{H}px; background:{BG}; color:{BONE}; font-family:'Barlow Condensed' }}
svg.art {{ position:absolute; inset:0 }}
.stn {{ font: 400 11.5px 'Plex Mono'; fill:{GOLD} }}
.tick {{ font: 400 9.5px 'Plex Mono'; fill:{BONE}; fill-opacity:.62; letter-spacing:.06em }}
.mono {{ font-family:'Plex Mono'; font-weight:400; text-transform:uppercase; letter-spacing:.16em }}
.strip {{ position:absolute; left:64px; right:64px; top:62px; display:flex; justify-content:space-between;
         font-size:11px; color:{BONE}; opacity:.66 }}
.legend {{ position:absolute; left:64px; top:758px; font-size:10.5px; color:{BONE}; opacity:.72; letter-spacing:.14em;
          display:flex; gap:22px }}
.legend b {{ color:{GOLD}; font-weight:400 }}
.kicker {{ position:absolute; left:64px; top:808px; display:flex; align-items:center; gap:14px;
          font-size:14px; color:{GOLD}; letter-spacing:.24em }}
h1 {{ position:absolute; left:58px; top:834px; font-family:'League Gothic'; font-weight:400; font-size:142px;
     line-height:.84; letter-spacing:.004em; color:{BONE}; text-transform:uppercase }}
h1 .dot {{ color:{GOLD} }}
.sub {{ position:absolute; left:64px; top:1078px; font-family:'Instrument Serif'; font-style:italic; font-size:33px;
       color:{BONE}; opacity:.9; letter-spacing:.005em }}
.facts {{ position:absolute; left:64px; right:64px; top:1134px; display:grid; grid-template-columns:1fr 1fr 1fr; }}
.fact {{ border-left:1px solid rgba(242,194,48,.55); padding:2px 0 0 16px }}
.fact .n {{ font-family:'Plex Mono'; font-size:10.5px; color:{GOLD}; letter-spacing:.14em }}
.fact .big {{ font-weight:700; font-size:27px; letter-spacing:.02em; line-height:1.02; margin-top:6px; text-transform:uppercase }}
.fact .small {{ font-family:'Plex Mono'; font-size:11px; letter-spacing:.06em; opacity:.68; margin-top:6px }}
.foot {{ position:absolute; left:64px; right:64px; top:1240px; border-top:1px solid rgba(239,232,216,.22); padding-top:14px;
        display:flex; justify-content:space-between; align-items:baseline }}
.cta {{ font-weight:600; font-size:20px; letter-spacing:.12em; text-transform:uppercase }}
.cta .ph {{ color:{GOLD}; font-weight:700; font-size:30px; letter-spacing:.06em; margin-left:12px }}
.mail {{ font-size:12.5px; letter-spacing:.08em; text-transform:none; opacity:.8; margin-top:6px; font-weight:400 }}
.fine {{ font-size:10px; opacity:.55; letter-spacing:.1em; text-align:right; line-height:1.6 }}
.stations {{ position:absolute; left:660px; right:64px; top:858px; font-size:11px; letter-spacing:.1em; color:{BONE} }}
.stations .hd {{ color:{GOLD}; margin-bottom:12px; font-size:10.5px; letter-spacing:.2em }}
.stations .row {{ display:flex; align-items:baseline; gap:10px; padding:7px 0; border-top:1px solid rgba(239,232,216,.14); opacity:.78 }}
.stations .row i {{ flex:1; border-bottom:1px dotted rgba(239,232,216,.35); transform:translateY(-3px) }}
@media print {{ .grain {{ display:none }} }}
.grain {{ position:absolute; inset:0; pointer-events:none; opacity:.16; mix-blend-mode:screen }}
</style></head><body><div class="plate">
<svg class="art" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{terrain}{marks}</svg>

<div class="strip mono"><span>Plate 01 &nbsp;·&nbsp; Ridge &amp; Valley</span><span>Upper Dauphin County, PA</span><span>Scale 1:63,360</span></div>
<div class="legend mono"><span><b>A</b>&nbsp; Mahantango Mtn</span><span><b>B</b>&nbsp; Berry Mtn</span><span><b>C</b>&nbsp; Peters Mtn</span><span><b>~</b>&nbsp; Susquehanna R.</span></div>

<div class="kicker mono"><svg width="20" height="22" viewBox="0 0 20 22">{key}</svg>Pennsylvania Army National Guard</div>
<h1>Serve where<br>you’re from<span class="dot">.</span></h1>
<div class="stations mono"><div class="hd">Home ground</div>
<div class="row"><span>Lykens</span><i></i><span>40.57°N 76.70°W</span></div>
<div class="row"><span>Halifax</span><i></i><span>40.47°N 76.93°W</span></div>
<div class="row"><span>Ft. Indiantown Gap</span><i></i><span>40.44°N 76.58°W</span></div></div>
<div class="sub">Train part-time. Keep your roots here.</div>

<div class="facts">
  <div class="fact"><div class="n">01</div><div class="big">One weekend<br>a month</div><div class="small">Typically — plus about two weeks a year</div></div>
  <div class="fact"><div class="n">02</div><div class="big">Up to $250<br>per semester hour</div><div class="small">Federal Tuition Assistance</div></div>
  <div class="fact"><div class="n">03</div><div class="big">Up to<br>$50,000</div><div class="small">In student loan repayment</div></div>
</div>

<div class="foot"><div class="cta">Talk to Mason Kohuth<span class="ph">(717) 673-5061</span><div class="mail mono">mason.s.kohuth.mil@army.mil</div></div>
<div class="fine mono">nationalguard.com<br>Eligibility and benefits vary by job, state and service.</div></div>

<svg class="grain" width="{W}" height="{H}"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7"/>
<feColorMatrix values="0 0 0 0 .94  0 0 0 0 .91  0 0 0 0 .85  0 0 0 1.4 -.55"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg>
</div></body></html>"""


def render(html: pathlib.Path, name: str) -> None:
    prof = pathlib.Path(os.environ.get("TMPDIR", "/tmp")) / "hs-prof-ridge"
    prof.mkdir(exist_ok=True)
    base = [str(HEADLESS), f"--user-data-dir={prof}", "--disable-gpu", "--hide-scrollbars",
            "--run-all-compositor-stages-before-draw", "--virtual-time-budget=4000"]
    url = html.as_uri()
    subprocess.run(base + ["--no-pdf-header-footer", f"--print-to-pdf={OUT / (name + '.pdf')}", url], check=True, capture_output=True)
    for scale, suffix in ((2, "@2x"), (1, "")):
        subprocess.run(base + [f"--window-size={W},{H}", f"--force-device-scale-factor={scale}",
                               f"--screenshot={OUT / (name + suffix + '.png')}", url], check=True, capture_output=True)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    html = HTML.format(fonts=font_faces(), W=W, H=H, BG=BG, BONE=BONE, GOLD=GOLD,
                       terrain=terrain_svg(), marks=corner_marks(), key=keystone(1, 1, 18))
    out = OUT / "ridge-survey.html"
    out.write_text(html)
    print(f"wrote {out} ({out.stat().st_size // 1024} KB)")
    if "--no-render" not in sys.argv:
        render(out, "ridge-survey")
        print("rendered pdf + png")


if __name__ == "__main__":
    main()
