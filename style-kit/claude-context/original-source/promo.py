#!/usr/bin/env python3
"""Recruiter promo flyer (Instagram 1080x1350): Mason Kohuth, PA Army National Guard.

Usage: python3 -I promo.py [--no-render]   (render needs the Bash sandbox off)
Drop a square-ish headshot at assets/photos/headshot.jpg and it replaces the MK monogram.
Outputs: build/recruiter-promo.{html,png,pdf} and build/recruiter-promo@2x.png
"""
import base64, html as htmlmod, os, pathlib, subprocess, sys, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent
FONTS_DIR = ROOT / "assets" / "fonts"
PHOTOS = ROOT / "assets" / "photos"
OUT = ROOT / "build"
HEADLESS = pathlib.Path.home() / "Library/Caches/ms-playwright/chromium_headless_shell-1234/chrome-headless-shell-mac-arm64/chrome-headless-shell"
W, H = 1080, 1350
NAME = "recruiter-promo"
EMAIL = "mason.s.kohuth.mil@army.mil"
MAIL_SUBJECT = "Questions about the PA Army National Guard"
MAIL_BODY = """Hi SGT Kohuth,

I saw your flyer and I'd like to learn more about joining the Pennsylvania Army National Guard.

Name:
Phone:
Town:
Best time to reach me:

Thanks!"""
# quote_via=quote keeps spaces as %20: mail apps show "+" literally
MAILTO = "mailto:" + EMAIL + "?" + urllib.parse.urlencode({"subject": MAIL_SUBJECT, "body": MAIL_BODY}, quote_via=urllib.parse.quote)

FONTS = [
    ("League Gothic", "LeagueGothic-Regular-static.woff2", "400"),
    ("Barlow Condensed", "BarlowCondensed-SemiBold.ttf", "600"),
    ("Barlow Condensed", "BarlowCondensed-Bold.ttf", "700"),
    ("Barlow Condensed", "BarlowCondensed-ExtraBold.ttf", "800"),
    ("Barlow", "Barlow-Regular.ttf", "400"),
    ("Barlow", "Barlow-Medium.ttf", "500"),
    ("Barlow", "Barlow-SemiBold.ttf", "600"),
]


def b64(p: pathlib.Path) -> str:
    return base64.b64encode(p.read_bytes()).decode()


def font_faces() -> str:
    out = []
    for fam, f, w in FONTS:
        p = FONTS_DIR / f
        mime, fmt = ("font/woff2", "woff2") if p.suffix == ".woff2" else ("font/ttf", "truetype")
        out.append(f"@font-face{{font-family:'{fam}';src:url(data:{mime};base64,{b64(p)}) format('{fmt}');"
                   f"font-weight:{w};font-style:normal;font-display:block}}")
    return "\n".join(out)


def avatar() -> str:
    head = PHOTOS / "headshot.jpg"
    if head.exists():
        return f'<div class="avatar" style="background-image:url(data:image/jpeg;base64,{b64(head)})"></div>'
    return '<div class="avatar mono-av">MK</div>'


# 1.75px gold line icons on a 40px grid
ICONS = {
    "cal": '<rect x="6" y="9" width="28" height="25" rx="3"/><path d="M6 16h28M13 5v7M27 5v7"/><rect x="11" y="21" width="6" height="6" fill="currentColor" stroke="none"/>',
    "cap": '<path d="M3 15 20 8l17 7-17 7z"/><path d="M10 18.5v8c0 2.5 4.5 4.5 10 4.5s10-2 10-4.5v-8"/><path d="M34 16.3v9"/>',
    "loan": '<rect x="5" y="9" width="30" height="22" rx="3"/><path d="M23.5 15.5c-.8-1.2-2.1-1.8-3.6-1.8-2 0-3.4 1-3.4 2.6 0 3.6 7.2 1.8 7.2 5.5 0 1.6-1.5 2.7-3.6 2.7-1.7 0-3.1-.7-3.9-2M20 11.8v2M20 24.6v2"/>',
    "health": '<path d="M20 4 33 9v9c0 8.5-5.6 14.6-13 18-7.4-3.4-13-9.5-13-18V9z"/><path d="M20 13v12M14 19h12"/>',
}


def icon(k: str) -> str:
    return (f'<svg class="ic" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.9" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>')


def keystone() -> str:
    return ('<svg width="18" height="20" viewBox="0 0 18 20"><polygon points="1,1 17,1 16,4 16.6,4 14,19 4,19 1.4,4 2,4" '
            'fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="miter"/></svg>')


HTML = """<!doctype html><html><head><meta charset="utf-8"><title>Talk to Mason: PA Army National Guard</title>
<style>
{fonts}
@page {{ size:{W}px {H}px; margin:0 }}
* {{ margin:0; padding:0; box-sizing:border-box }}
:root {{ --gold:#ffcc01; --ink:#0d0d0e; --char:#17181a; --white:#f6f3ec; --mute:rgba(246,243,236,.72) }}
html,body {{ width:{W}px; height:{H}px; background:var(--ink); overflow:hidden }}
.page {{ position:relative; width:{W}px; height:{H}px; background:var(--ink); color:var(--white); font-family:'Barlow' }}

.hero {{ position:absolute; left:0; top:0; width:{W}px; height:640px;
        background:url(data:image/jpeg;base64,{hero}) center/cover no-repeat }}
.hero::after {{ content:""; position:absolute; inset:0;
  background:linear-gradient(180deg, rgba(13,13,14,.55) 0%, rgba(13,13,14,0) 18%, rgba(13,13,14,0) 38%, rgba(13,13,14,.78) 66%, var(--ink) 100%),
             linear-gradient(90deg, rgba(13,13,14,.55) 0%, rgba(13,13,14,0) 55%) }}
.credit {{ position:absolute; right:40px; top:600px; z-index:2; font-size:10.5px; letter-spacing:.04em; color:rgba(246,243,236,.45) }}

.top {{ position:absolute; z-index:2; left:56px; right:56px; top:44px; display:flex; justify-content:space-between; align-items:center }}
.lock {{ display:flex; align-items:center; gap:10px; color:var(--gold); font:700 19px 'Barlow Condensed'; letter-spacing:.16em; text-transform:uppercase }}
.tag {{ font:600 15px 'Barlow Condensed'; letter-spacing:.18em; text-transform:uppercase; color:var(--ink); background:var(--gold);
       padding:7px 14px 6px; border-radius:2px }}

h1 {{ position:absolute; z-index:2; left:52px; top:338px; font:400 156px/.86 'League Gothic'; text-transform:uppercase; letter-spacing:.005em }}
h1 .q {{ color:var(--gold); display:block }}
.sub {{ position:absolute; z-index:2; left:56px; right:56px; top:622px; font:500 26px/1.3 'Barlow'; color:var(--mute) }}

.card {{ position:absolute; left:56px; right:56px; top:690px; display:flex; align-items:center; gap:26px;
        padding:20px 26px; background:var(--char); border-left:6px solid var(--gold); border-radius:4px }}
.avatar {{ flex:none; width:128px; height:128px; border-radius:50%; background:center 30%/cover no-repeat; border:4px solid var(--gold) }}
.mono-av {{ display:flex; align-items:center; justify-content:center; background:#26282b; color:var(--gold); font:400 52px 'League Gothic'; letter-spacing:.04em }}
.who .nm {{ font:800 40px/1 'Barlow Condensed'; text-transform:uppercase; letter-spacing:.02em }}
.who .role {{ margin-top:6px; font:700 17px 'Barlow Condensed'; letter-spacing:.14em; text-transform:uppercase; color:var(--gold) }}
.who .line {{ margin-top:9px; font:400 19px/1.35 'Barlow'; color:var(--mute) }}

.ben {{ position:absolute; left:56px; right:56px; top:888px; display:grid; grid-template-columns:repeat(4,1fr); gap:0 }}
.b {{ padding:0 18px 0 0 }}
.b + .b {{ padding-left:20px; border-left:1px solid rgba(246,243,236,.14) }}
.ic {{ width:40px; height:40px; color:var(--gold) }}
.b h3 {{ margin-top:10px; font:800 23px/1.02 'Barlow Condensed'; text-transform:uppercase; letter-spacing:.03em }}
.b p {{ margin-top:6px; font:400 15.5px/1.32 'Barlow'; color:var(--mute) }}
.b p b {{ color:var(--white); font-weight:600 }}

.steps {{ position:absolute; left:56px; right:56px; top:1062px; display:flex; align-items:center; gap:14px;
         font:700 19px 'Barlow Condensed'; letter-spacing:.06em; text-transform:uppercase }}
.steps .lbl {{ color:var(--gold); letter-spacing:.16em; font-size:16px; margin-right:6px }}
.steps .n {{ display:inline-flex; width:28px; height:28px; border-radius:50%; background:var(--gold); color:var(--ink);
            align-items:center; justify-content:center; font:800 16px 'Barlow Condensed'; margin-right:9px; letter-spacing:0 }}
.steps .ar {{ color:rgba(246,243,236,.35); font-weight:600 }}

.cta {{ position:absolute; left:0; right:0; top:1116px; height:168px; background:var(--gold); color:var(--ink);
       display:flex; align-items:center; justify-content:space-between; padding:0 56px }}
.cta .k {{ font:800 18px 'Barlow Condensed'; letter-spacing:.16em; text-transform:uppercase }}
.cta a {{ display:block; color:inherit; text-decoration:none }}
.cta .ph {{ font:400 84px/.92 'League Gothic'; letter-spacing:.01em; margin-top:4px }}
.cta .em {{ font:600 21px 'Barlow'; margin-top:4px }}
.cta .trust {{ text-align:right; font:800 29px/1.08 'Barlow Condensed'; text-transform:uppercase; letter-spacing:.02em }}
.cta a.pill {{ display:inline-block; margin-top:12px; background:var(--ink); color:var(--gold); padding:10px 20px 9px;
             font:800 18px 'Barlow Condensed'; letter-spacing:.16em; border-radius:2px }}

.fine {{ position:absolute; left:56px; right:56px; top:1300px; display:flex; justify-content:space-between;
        font:400 12.5px 'Barlow'; letter-spacing:.02em; color:rgba(246,243,236,.55) }}
</style></head><body><div class="page">

<div class="hero"></div>
<div class="top"><div class="lock">{key}Pennsylvania Army National Guard</div><div class="tag">Now recruiting</div></div>

<h1><span class="q">Got questions?</span>Ask me directly.</h1>
<div class="sub">Straight answers about part-time Guard service, paying for school, and benefits.</div>

<div class="card">{avatar}<div class="who">
  <div class="nm">SGT Mason Kohuth</div>
  <div class="role">Pennsylvania Army National Guard Recruiter</div>
  <div class="line">I’ll answer your questions honestly and help you decide.</div>
</div></div>

<div class="ben">
  <div class="b">{i_cal}<h3>Part-time<br>service</h3><p>Typically <b>one weekend a month</b> and about two weeks a year</p></div>
  <div class="b">{i_cap}<h3>College<br>help</h3><p><b>Fully paid tuition</b> at PA state schools (PASSHE)</p></div>
  <div class="b">{i_loan}<h3>Loan<br>repayment</h3><p><b>Up to $50,000</b> toward student loans</p></div>
  <div class="b">{i_health}<h3>Health<br>coverage</h3><p><b>Low-cost</b> TRICARE Reserve Select</p></div>
</div>

<div class="steps"><span class="lbl">How it works</span>
  <span><span class="n">1</span>Call or email me</span><span class="ar">→</span>
  <span><span class="n">2</span>We talk, no pressure</span><span class="ar">→</span>
  <span><span class="n">3</span>You decide</span></div>

<div class="cta">
  <div><div class="k">Call or email Mason today</div><a class="ph" href="tel:+17176735061">(717) 673-5061</a><a class="em" href="{mailto}">mason.s.kohuth.mil@army.mil</a></div>
  <div class="trust">No pressure.<br>No commitment to talk.<br><a class="pill" href="{mailto}">TALK TO MASON →</a></div>
</div>

<div class="fine"><span>Eligibility varies by job, state and service. State tuition (PA Guard EAP) requires a 6-year commitment.</span><span>nationalguard.com &nbsp;·&nbsp; Photo: U.S. Army National Guard, Staff Sgt. Tawny Schmit</span></div>
</div></body></html>"""


def render(html: pathlib.Path) -> None:
    prof = pathlib.Path(os.environ.get("TMPDIR", "/tmp")) / "hs-prof-promo"
    prof.mkdir(exist_ok=True)
    base = [str(HEADLESS), f"--user-data-dir={prof}", "--disable-gpu", "--hide-scrollbars",
            "--run-all-compositor-stages-before-draw", "--virtual-time-budget=4000"]
    url = html.as_uri()
    subprocess.run(base + ["--no-pdf-header-footer", f"--print-to-pdf={OUT / (NAME + '.pdf')}", url], check=True, capture_output=True)
    for scale, suffix in ((2, "@2x"), (1, "")):
        subprocess.run(base + [f"--window-size={W},{H}", f"--force-device-scale-factor={scale}",
                               f"--screenshot={OUT / (NAME + suffix + '.png')}", url], check=True, capture_output=True)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    html = HTML.format(fonts=font_faces(), W=W, H=H, hero=b64(PHOTOS / "hero.jpg"), key=keystone(), avatar=avatar(),
                       mailto=htmlmod.escape(MAILTO), i_cal=icon("cal"), i_cap=icon("cap"), i_loan=icon("loan"), i_health=icon("health"))
    out = OUT / f"{NAME}.html"
    out.write_text(html)
    print(f"wrote {out} ({out.stat().st_size // 1024} KB)")
    if "--no-render" not in sys.argv:
        render(out)
        print("rendered pdf + png")


if __name__ == "__main__":
    main()
