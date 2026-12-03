# Mason's recruiting site

Static one-page site in `site/`, deployed to Cloudflare Workers (static assets) with `npx wrangler deploy`.
The owner is not a sysadmin: explain each step in one plain sentence and ask before anything that costs money,
deletes something, or changes existing DNS records.

## Rules
- Keep every `mailto:` link inside `<!--email_off-->` … `<!--/email_off-->` (Cloudflare Email Obfuscation breaks them otherwise).
  After a deploy, confirm the live page has no `/cdn-cgi/l/email-protection` links.
- Benefit claims stay as written unless the owner gives a source: fully paid tuition at PA state schools (PASSHE) via the
  PA Guard EAP (6-year commitment), up to $50,000 student loan repayment, low-cost TRICARE Reserve Select, "may be eligible
  for bonuses", and "Eligibility varies by job, state and service."
- Keep the footer disclaimer ("Personal page. Views are my own…"). Never call the site official.
- No JavaScript, trackers or third-party scripts unless the owner asks. No secrets in this repo.
- Contact: (717) 673-5061, mason.s.kohuth.mil@army.mil. The pre-filled email link is in `site/index.html`.
