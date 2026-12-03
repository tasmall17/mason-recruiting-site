# Mason Kohuth: recruiting link page

One-page "link in bio" site for SGT Mason Kohuth, Pennsylvania Army National Guard recruiter.
The **Talk to Mason** button opens an email that's already written; the phone number taps to call.

Live demo (temporary): https://arpa-lab.dev/mason/

## What's here

| Path | What it is |
| --- | --- |
| `site/index.html` | The whole page (HTML + CSS, no JavaScript) |
| `site/mason.jpg` | Headshot |
| `site/fonts/` | League Gothic, Barlow, Barlow Condensed (SIL Open Font License, via Fontsource) |
| `wrangler.jsonc` | Cloudflare Workers settings: serves `site/` as a static site |
| `CLAUDE.md` | Rules Claude Code follows when you ask it to change the site |
| `tools/enable-ssh.sh` | Mason runs it: two-way SSH with Timothy over Tailscale (`--undo` turns it off) |
| `tools/pickup-mason.sh` | Timothy runs it: picks up Mason's key/address and sets up `ssh mason` |
| `ssh/` | PUBLIC keys and Tailscale addresses only |

## Put it online with Cloudflare (about 15 minutes)

1. Install Node.js LTS from https://nodejs.org
2. In this folder run:
   ```bash
   npx wrangler login     # opens your browser: click Allow
   npx wrangler deploy    # prints a *.workers.dev link where the site is live
   ```
3. Own domain: buy it in the Cloudflare dashboard (Domain Registration → Register Domains), then in
   `wrangler.jsonc` uncomment the `routes` block, put in your domain, and run `npx wrangler deploy` again.

Or open this folder in Claude Code (`claude`) and say: "Deploy this site to Cloudflare on YOURDOMAIN.com."

## Updating

Edit `site/index.html`, then `npx wrangler deploy`. Or tell Claude Code what to change.

## Gotcha: Cloudflare email protection

Cloudflare's Email Obfuscation rewrites `mailto:` links into a `/cdn-cgi/l/email-protection` page.
The email links are wrapped in `<!--email_off-->` … `<!--/email_off-->` so Cloudflare leaves them alone. Keep that wrapper.

## Before it goes public

- Get your chain of command's OK; it shows you in uniform with Guard benefits.
- Keep the footer line "Personal page. Views are my own…" (Army guidance for personal accounts).
- Benefit wording comes from pa.ng.mil (EAP) and nationalguard.com. Keep "Eligibility varies by job, state and service."
- The page has `<meta name="robots" content="noindex">` so search engines skip it. Remove that line when you want Google to find it.

## SSH with Timothy (optional)

Mason, in a Terminal window: `git pull && bash tools/enable-ssh.sh` (or tell Claude Code "set up SSH with Timothy").
It adds Timothy's key, turns on Remote Login for your user only (keys only, no passwords), installs Tailscale,
makes your own key and uploads its public half here. Then share your Mac with Timothy in the Tailscale admin page.
Turn it off any time: `bash tools/enable-ssh.sh --undo`. Personal Macs only, never a government computer.
