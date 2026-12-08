# Recruiter Promo Style Kit

Everything needed to make another flyer in the "Got questions? Ask me directly." style.
Originally built 2026-12-02 for SGT Mason Kohuth (PA Army National Guard), Instagram 1080×1350.

## How it was made

- **No design skill.** The layout is hand-written HTML/CSS inside `build.py`.
  (canvas-design made an earlier art piece that was rejected; the Adobe Express skill returned nothing.)
- **Copy** was written by the `content-marketer` agent.
- **Rendering:** headless Chrome (Playwright's chrome-headless-shell) screenshots the HTML to PNG and prints the PDF.

## Make a new one

1. Edit the text inside `HTML = """..."""` in `build.py` (name, phone, email, benefits, headline).
2. Swap `photos/hero.jpg` (background) and `photos/headshot.jpg` (round avatar). No headshot → "MK" monogram.
3. Run `python3 -I build.py` (Bash sandbox off). Output lands in `build/`.
   Use `--no-render` to write the HTML only.

## Folder

| Path | What |
|---|---|
| `build.py` | The template: colours, fonts, layout, icons, render step |
| `fonts/` | The 7 font files it embeds |
| `photos/` | `hero.jpg` (Iowa ARNG photo, SSgt Tawny Schmit, credited on flyer), `headshot.jpg` |
| `examples/` | Finished flyer: `.png`, `@2x.png`, `.pdf` |
| `caption-example.md` | Instagram caption that went with it |

## The style

**Mood:** dark recruiting ad. Photo fades into near-black, one gold accent, solid gold CTA band.

### Colours

| Role | Hex |
|---|---|
| Gold accent + CTA band | `#ffcc01` |
| Background | `#0d0d0e` |
| Card panel | `#17181a` |
| Off-white text | `#f6f3ec` |
| Muted text | `#f6f3ec` at 72% |
| Divider lines | `#f6f3ec` at 14% |

Gold is the only colour. No olive/army green.

### Type

| Font | Weight | Used for |
|---|---|---|
| League Gothic | 400 | Headline (156px, line-height .86), phone number (84px) |
| Barlow Condensed | 600–800 | All-caps labels, name, benefit titles, buttons; letter-spacing .14–.18em on small labels |
| Barlow | 400–600 | Subline (26px), body (15.5–19px) |

All three are free Google Fonts.

### Layout (top → bottom, 56px side margins)

1. **Hero photo**, 640px tall, dark gradient fading to background; gold keystone lockup top-left, gold "Now recruiting" tag top-right
2. **Headline**, 2 lines: question in gold, answer in off-white
3. **Subline**, one muted sentence
4. **Recruiter card**: 128px round photo with 4px gold ring, 6px gold left border, name / gold role / one-line promise
5. **4 benefit columns**: 40px gold line icons (1.9px stroke), 2-line all-caps title, short text with the key phrase bolded in white
6. **How it works**: 3 gold numbered circles with arrows
7. **Gold CTA band**, full width, 168px: label + giant phone + email on the left; "No pressure." lines + black pill button on the right
8. **Fine print** footer, 12.5px, 55% white

### Copy pattern

- Headline = question the reader has + direct answer ("Got questions? / Ask me directly.")
- Benefits: verified numbers only, no bonus figures
- Trust lines in the CTA: "No pressure. No commitment to talk."
- Phone and email are clickable in the PDF (`tel:` and a prefilled `mailto:`)

## Claude context (`claude-context/`)

| Path | What |
|---|---|
| `project-notes/` | The project's `CLAUDE.md`, `memory.md` (decisions + fixes), `philosophy.md` (the rejected "Ridge Survey" art direction) |
| `original-source/` | `promo.py` (this flyer), `promo_v2.py` (v2 with Mason's photo as hero), `make.py` (the art version), v2 caption |
| `session-history/mason_flyer-session.md` | Readable log of the 2026-12-02 Claude Code session that built it |
| `session-history/subagents/` | Logs of the 4 sub-agents: content-marketer copy, copy review, 2 web research runs |

The original session's scratchpad was in a temp folder and had already been cleared, so it isn't included.
This public copy of the session log has the conversation text only: tool calls and their output are removed, and personal and home-network details are redacted.
