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

## SSH setup with Timothy (when Mason asks)
Trigger phrases: "set up SSH with Timothy", "pick up the SSH file from GitHub", "run the SSH setup", "let Timothy in".
1. `git pull` in this repo so `tools/enable-ssh.sh` and `ssh/timothy.pub` are current.
2. Confirm in chat that this is Mason's PERSONAL Mac, not a government computer. Stop if it isn't.
3. The script needs his Mac password, which you can't type. Open a real Terminal window that runs it:
   `osascript -e 'tell application "Terminal" to do script "cd \"'"$PWD"'\" && bash tools/enable-ssh.sh"' -e 'tell application "Terminal" to activate'`
   Tell Mason: answer "y", type your Mac password, log in to Tailscale if asked.
4. When he says it finished: `git pull` and `git log -1 -- ssh/` (or check for a "SSH key from Mason" issue) to confirm
   his public key reached GitHub. Then remind him of the last step: Tailscale admin page -> "..." next to his Mac ->
   Share -> the email Timothy gives him.
5. To turn it all off: same as step 3 with `bash tools/enable-ssh.sh --undo`, then remove the Tailscale share.
Never commit private keys. `ssh/` holds PUBLIC keys and Tailscale addresses only.
