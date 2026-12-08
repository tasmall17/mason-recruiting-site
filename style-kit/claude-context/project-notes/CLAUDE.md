# Guard-Rural-PA-Flyer

One-page Instagram recruiting flyer (1080x1350) for the PA Army National Guard, aimed at 20-somethings in Lykens / Halifax (Upper Dauphin Co.); "Home ground" panel was "Stations" until it read as an armory claim. Made with the canvas-design skill.
**Read `memory.md` before changing anything.**

- Edit `make.py` (art + HTML template in one file), then `python3 -I make.py` with the Bash sandbox off.
- Outputs: `build/ridge-survey.png` (1080x1350), `build/ridge-survey@2x.png`, `build/ridge-survey.pdf`.
- `philosophy.md` = design philosophy; `caption.md` = Instagram caption + hashtags.

## Recruiter promo flyer (marketing version, 2026-12-02)
- `promo.py` -> `build/recruiter-promo.{png,pdf}`; caption in `caption-promo.md`. Copy written by the content-marketer agent.
- Drop a headshot at `assets/photos/headshot.jpg` and re-run `python3 -I promo.py` to replace the MK monogram.

## v2 + Instagram kit (2026-12-02)
- `promo_v2.py` -> `build/recruiter-promo-v2.{png,pdf}` (Mason's photo as hero, DM / call / link-in-bio CTA, disclaimer); caption `caption-promo-v2.md`.
- Link-in-bio page source `linkpage/`, live (public, temp) at https://arpa-lab.dev/mason/ — hosting notes in ~/Claude-Code/home-lab/memory.md.
- Setup guide for Mason: Claude Doc "Mason's Instagram Recruiting Setup" https://claude.ai/artifact/Snd4nNci562tPNNk2xoZB1
- Cloudflare self-hosting guide for Mason (Claude Code prompt + do-it-yourself steps): https://claude.ai/artifact/TqBssCmYTgdjVjXhPKth3K ; starter kit `build/mason-site-starter.zip` (= linkpage/).
- GitHub (PUBLIC since 2026-12-02, commits use the GitHub noreply email): https://github.com/tasmall17/mason-recruiting-site — local clone `mason-site/` (site/ = copy of linkpage/; keep them in sync).

## Style kit (2026-12-07)
- `recruiter-promo-style-kit/` = self-contained copy of the promo style: `README.md` (style guide), `build.py` (standalone template), fonts, photos, example renders.
