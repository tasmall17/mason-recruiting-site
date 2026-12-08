#!/usr/bin/env python3
"""Recruiter promo flyer v2 (Instagram 1080x1350), rebuilt from the Instagram research (2026-12-02):
- the real recruiter is the hero (a person beats a stock silhouette)
- Instagram post images aren't clickable, so the CTA is "DM me" / "link in bio" / the phone number
- personal-account disclaimer, since he's in uniform (army.mil/socialmedia/personal)

Usage: python3 -I promo_v2.py   (render needs the Bash sandbox off)
Outputs: build/recruiter-promo-v2.{html,png,pdf} and build/recruiter-promo-v2@2x.png
"""
import importlib.util, pathlib, subprocess, os

ROOT = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("promo", ROOT / "promo.py")
promo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(promo)

W, H = promo.W, promo.H
NAME = "recruiter-promo-v2"
OUT = ROOT / "build"

ICON_DM = ('<svg class="ci" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" '
           'stroke-linejoin="round"><path d="M6 9h28v18H17l-7 6v-6H6z"/><path d="M12 16h16M12 21h10"/></svg>')
ICON_PH = ('<svg class="ci" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
           'stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 '
           '2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 '
           '2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>')
ICON_LINK = ('<svg class="ci" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
             'stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>')

HTML = """<!doctype html><html><head><meta charset="utf-8"><title>Got questions? Ask SGT Kohuth: PA Army National Guard</title>
<style>
{fonts}
@page {{ size:{W}px {H}px; margin:0 }}
* {{ margin:0; padding:0; box-sizing:border-box }}
:root {{ --gold:#ffcc01; --ink:#0d0d0e; --char:#17181a; --white:#f6f3ec; --mute:rgba(246,243,236,.74) }}
html,body {{ width:{W}px; height:{H}px; background:var(--ink); overflow:hidden }}
.page {{ position:relative; width:{W}px; height:{H}px; background:var(--ink); color:var(--white); font-family:'Barlow' }}

.hero {{ position:absolute; left:0; top:0; width:{W}px; height:800px;
        background:url(data:image/jpeg;base64,{hero}) center top/cover no-repeat }}
.hero::after {{ content:""; position:absolute; inset:0;
  background:linear-gradient(180deg, rgba(13,13,14,.62) 0%, rgba(13,13,14,0) 16%, rgba(13,13,14,0) 46%, rgba(13,13,14,.82) 70%, var(--ink) 97%) }}

.top {{ position:absolute; z-index:2; left:56px; right:56px; top:44px; display:flex; justify-content:space-between; align-items:center }}
.lock {{ display:flex; align-items:center; gap:10px; color:var(--gold); font:700 19px 'Barlow Condensed'; letter-spacing:.16em; text-transform:uppercase }}
.tag {{ font:700 15px 'Barlow Condensed'; letter-spacing:.18em; text-transform:uppercase; color:var(--ink); background:var(--gold);
       padding:7px 14px 6px; border-radius:2px }}

.who {{ position:absolute; z-index:2; left:56px; top:548px; display:flex; align-items:center; gap:14px;
       font:700 22px 'Barlow Condensed'; letter-spacing:.12em; text-transform:uppercase }}
.who b {{ color:var(--white); font-weight:800 }}
.who span {{ color:var(--gold) }}
.who i {{ width:8px; height:8px; background:var(--gold); border-radius:50%; display:inline-block }}
h1 {{ position:absolute; z-index:2; left:52px; top:588px; font:400 150px/.86 'League Gothic'; text-transform:uppercase; letter-spacing:.005em }}
h1 .q {{ color:var(--gold); display:block }}
.sub {{ position:absolute; z-index:2; left:56px; right:56px; top:850px; font:500 26px/1.3 'Barlow'; color:var(--mute) }}

.ben {{ position:absolute; left:56px; right:56px; top:912px; display:grid; grid-template-columns:repeat(4,1fr) }}
.b {{ padding:0 16px 0 0 }}
.b + .b {{ padding-left:20px; border-left:1px solid rgba(246,243,236,.14) }}
.ic {{ width:36px; height:36px; color:var(--gold) }}
.b h3 {{ margin-top:8px; font:800 22px/1.02 'Barlow Condensed'; text-transform:uppercase; letter-spacing:.03em }}
.b p {{ margin-top:5px; font:400 15px/1.3 'Barlow'; color:var(--mute) }}
.b p b {{ color:var(--white); font-weight:600 }}

.cta {{ position:absolute; left:0; right:0; top:1086px; height:182px; background:var(--gold); color:var(--ink); padding:22px 56px 0 }}
.cta .k {{ display:flex; justify-content:space-between; align-items:baseline; font:800 18px 'Barlow Condensed'; letter-spacing:.16em; text-transform:uppercase }}
.cta .k em {{ font-style:normal; letter-spacing:.08em; opacity:.75 }}
.ways {{ margin-top:16px; display:grid; grid-template-columns:1fr 1.35fr 1.1fr; }}
.way {{ display:flex; align-items:center; gap:14px; padding-right:18px }}
.way + .way {{ padding-left:22px; border-left:2px solid rgba(13,13,14,.22) }}
.ci {{ flex:none; width:40px; height:40px; color:var(--ink) }}
.way b {{ display:block; font:400 54px/.9 'League Gothic'; letter-spacing:.01em; text-transform:uppercase }}
.way small {{ display:block; margin-top:4px; font:600 16px/1.2 'Barlow' }}

.fine {{ position:absolute; left:56px; right:56px; top:1288px; display:flex; justify-content:space-between; gap:24px;
        font:400 12.5px/1.5 'Barlow'; letter-spacing:.02em; color:rgba(246,243,236,.55) }}
.fine span:last-child {{ text-align:right }}
</style></head><body><div class="page">

<div class="hero"></div>
<div class="top"><div class="lock">{key}Pennsylvania Army National Guard</div><div class="tag">Now recruiting</div></div>

<div class="who"><b>SGT Mason Kohuth</b><i></i><span>Your Guard recruiter</span></div>
<h1><span class="q">Got questions?</span>Ask me directly.</h1>
<div class="sub">Straight answers about part-time Guard service, paying for school, and benefits.</div>

<div class="ben">
  <div class="b">{i_cal}<h3>Part-time<br>service</h3><p>Typically <b>one weekend a month</b> and about two weeks a year</p></div>
  <div class="b">{i_cap}<h3>College<br>help</h3><p><b>Fully paid tuition</b> at PA state schools (PASSHE)</p></div>
  <div class="b">{i_loan}<h3>Loan<br>repayment</h3><p><b>Up to $50,000</b> toward student loans</p></div>
  <div class="b">{i_health}<h3>Health<br>coverage</h3><p><b>Low-cost</b> TRICARE Reserve Select</p></div>
</div>

<div class="cta">
  <div class="k"><span>3 ways to reach me</span><em>No pressure. No commitment to talk.</em></div>
  <div class="ways">
    <div class="way">{ic_dm}<div><b>DM me</b><small>Right here on Instagram</small></div></div>
    <div class="way">{ic_ph}<div><b>(717) 673-5061</b><small>Call me</small></div></div>
    <div class="way">{ic_link}<div><b>Link in bio</b><small>Tap to email me</small></div></div>
  </div>
</div>

<div class="fine"><span>Eligibility varies by job, state and service. You may be eligible for bonuses.<br>State tuition (PA Guard EAP) requires a 6-year commitment. nationalguard.com</span>
<span>Personal account. Views are my own and don't imply<br>endorsement by the Department of Defense.</span></div>
</div></body></html>"""


def main() -> None:
    OUT.mkdir(exist_ok=True)
    html = HTML.format(fonts=promo.font_faces(), W=W, H=H, hero=promo.b64(promo.PHOTOS / "hero-mason.jpg"), key=promo.keystone(),
                       i_cal=promo.icon("cal"), i_cap=promo.icon("cap"), i_loan=promo.icon("loan"), i_health=promo.icon("health"),
                       ic_dm=ICON_DM, ic_ph=ICON_PH, ic_link=ICON_LINK)
    out = OUT / f"{NAME}.html"
    out.write_text(html)
    print(f"wrote {out} ({out.stat().st_size // 1024} KB)")
    prof = pathlib.Path(os.environ.get("TMPDIR", "/tmp")) / "hs-prof-promo"
    prof.mkdir(exist_ok=True)
    base = [str(promo.HEADLESS), f"--user-data-dir={prof}", "--disable-gpu", "--hide-scrollbars",
            "--run-all-compositor-stages-before-draw", "--virtual-time-budget=4000"]
    url = out.as_uri()
    subprocess.run(base + ["--no-pdf-header-footer", f"--print-to-pdf={OUT / (NAME + '.pdf')}", url], check=True, capture_output=True)
    for scale, suffix in ((2, "@2x"), (1, "")):
        subprocess.run(base + [f"--window-size={W},{H}", f"--force-device-scale-factor={scale}",
                               f"--screenshot={OUT / (NAME + suffix + '.png')}", url], check=True, capture_output=True)
    print("rendered pdf + png")


if __name__ == "__main__":
    main()
