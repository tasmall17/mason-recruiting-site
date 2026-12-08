# Guard-Rural-PA-Flyer: memory

## Decisions (2026-12-02)
- Design philosophy "Ridge Survey": engraved contour lines of the ridge-and-valley ridges (Mahantango, Berry, Peters Mtn), Susquehanna water gap, gold hatched sun. Palette BG #0e1210, bone #efe8d8, gold #f2c230.
- POC on flyer (from Timothy): Mason Kohuth, (717) 673-5061, mason.s.kohuth.mil@army.mil. No rank printed (not confirmed).
- Copy reviewed by content-marketer agent: subline changed from "Stay in the valley" (reads as a location / no-deploy promise) to "Train part-time. Keep your roots here."
- Benefit wording reuses the verified claims in ../Guard-Halloween-Flyer/memory.md. Don't add bonus figures.
- Text lockup only; no ARNG logo redrawn.

## Problems & Solutions
- canvas-fonts TTFs (DM Mono, IBM Plex Mono, Instrument Serif) fail to load in headless Chrome (document.fonts status "error"). Fix: Fontsource woff2 from cdn.jsdelivr.net/npm/@fontsource/<font>/files/.
- npm shell function is broken (_load_nvm recursion); use curl for fonts.

## Recruiter promo (2026-12-02)
- Timothy rejected the art piece ("this is art"); wants marketing/promo flyers. Use content-marketer agent for copy, not canvas-design.
- Hero = anonymous dusk silhouettes (Iowa ARNG, SSgt Tawny Schmit) so no stranger's face reads as Mason.
- Adobe create_visual_design_express_skill returned only a sessionId (no playbook) twice on 2026-12-02.
- Headshot from Timothy (Messages, IMG_1773) saved as assets/photos/headshot-original.jpg; cropped headshot.jpg. Rank SGT read from the chevrons in that photo.
- To confirm before posting: PAO/command approval, whether texts are OK ("call or email" only now).
- 2026-12-02: Timothy swapped the "$250 per semester hour" (federal TA) claim for "fully paid tuition at PA state schools".
  Worded as "Fully paid tuition at PA state schools (PASSHE)" + fine print "State tuition (PA Guard EAP) requires a 6-year commitment".
  Basis: pa.ng.mil EAP = up to 100% PASSHE tuition full-time ($4,245/semester FY26), 6-year commitment, 10 semesters max;
  part-time is per-credit ($354/credit per PMR 621-5, Sept 2025). Penn State is not PASSHE (EAP pays only up to the PASSHE rate there).
