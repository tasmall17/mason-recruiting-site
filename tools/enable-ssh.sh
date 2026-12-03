#!/bin/bash
# Two-way SSH between Mason's Mac and Timothy's Mac, over Tailscale (private network, nothing opened to the internet).
#
#   Turn on / refresh:  bash tools/enable-ssh.sh       (run in a Terminal window: it needs your Mac password)
#   Turn off:           bash tools/enable-ssh.sh --undo
#
# What it does on THIS Mac (Mason's):
#   1. pulls the repo, adds Timothy's public key (ssh/timothy.pub) so Timothy can log in with his key only
#   2. turns off password logins over SSH, turns on Remote Login for Mason's user only
#   3. installs/opens Tailscale
#   4. makes Mason's own key (~/.ssh/id_ed25519_timothy) so Mason can SSH to Timothy
#   5. uploads Mason's PUBLIC key + this Mac's Tailscale address to GitHub (ssh/mason.pub, ssh/mason-host.txt)
#   6. if Timothy has shared his address (ssh/timothy-host.txt), adds "ssh timothy" to ~/.ssh/config
# Personal Macs only. Never run this on a government computer. Safe to run again: every step checks first.
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
KEY_TAG='timothy-to-mason-mac'
FALLBACK_KEY='ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAID9weUyE3+7YGn0fTZGM5K8Sjdlvz5fBiAZN5zz3lXTr timothy-to-mason-mac'
MY_KEY="$HOME/.ssh/id_ed25519_timothy"
DROPIN=/etc/ssh/sshd_config.d/100-keys-only.conf
TS=/Applications/Tailscale.app/Contents/MacOS/Tailscale
ME=$(whoami)

say()  { printf '\n\033[1;33m==> %s\033[0m\n' "$*"; }
ok()   { printf '    \033[32mOK\033[0m  %s\n' "$*"; }
warn() { printf '    \033[31m!!\033[0m  %s\n' "$*"; }

# Replace (or add) a marked block in a file, so re-runs never duplicate lines.
upsert_block() {  # file name content
  local f="$1" name="$2" content="$3" tmp
  touch "$f"; tmp=$(mktemp)
  awk -v b="# >>> $name (managed by mason-recruiting-site)" -v e="# <<< $name" '
    $0==b{skip=1; next} $0==e{skip=0; next} !skip{print}' "$f" > "$tmp"
  printf '%s\n%s\n%s\n' "# >>> $name (managed by mason-recruiting-site)" "$content" "# <<< $name" >> "$tmp"
  mv "$tmp" "$f"
}
remove_block() {  # file name
  local f="$1" name="$2" tmp
  [ -f "$f" ] || return 0; tmp=$(mktemp)
  awk -v b="# >>> $name (managed by mason-recruiting-site)" -v e="# <<< $name" '
    $0==b{skip=1; next} $0==e{skip=0; next} !skip{print}' "$f" > "$tmp"; mv "$tmp" "$f"
}
remote_login_on()  { sudo systemsetup -setremotelogin on >/dev/null 2>&1 || sudo launchctl load -w /System/Library/LaunchDaemons/ssh.plist >/dev/null 2>&1; }
remote_login_off() { sudo systemsetup -f -setremotelogin off >/dev/null 2>&1 || sudo launchctl unload -w /System/Library/LaunchDaemons/ssh.plist >/dev/null 2>&1; }
sshd_running()     { sudo launchctl print system/com.openssh.sshd >/dev/null 2>&1; }

[ "$(uname)" = Darwin ] || { echo "This script is for macOS."; exit 1; }
[ "$ME" != root ] || { echo "Run it as yourself, not with sudo (it asks for your password when needed)."; exit 1; }
if [ ! -t 0 ]; then
  echo "This needs a real Terminal window (it asks for the Mac password)."
  echo "Claude: open one for the user with:"
  echo "  osascript -e 'tell application \"Terminal\" to do script \"cd \\\"$REPO\\\" && bash tools/enable-ssh.sh\"' -e 'tell application \"Terminal\" to activate'"
  exit 2
fi

# ---------------------------------------------------------------- undo
if [ "${1:-}" = "--undo" ]; then
  say "Removing the SSH setup"
  if [ -f ~/.ssh/authorized_keys ]; then
    grep -v "$KEY_TAG" ~/.ssh/authorized_keys > ~/.ssh/authorized_keys.tmp || true
    mv ~/.ssh/authorized_keys.tmp ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys
    ok "Timothy's key removed (he can't log in any more)"
  fi
  remove_block ~/.ssh/config timothy && ok "'ssh timothy' shortcut removed"
  sudo rm -f "$DROPIN" && ok "key-only setting removed"
  remote_login_off && ok "Remote Login turned off" || warn "Turn off Remote Login yourself: System Settings > General > Sharing"
  echo
  echo "Last step: https://login.tailscale.com/admin/machines -> '...' next to this Mac -> remove the share with Timothy."
  exit 0
fi

# ---------------------------------------------------------------- setup
echo "This sets up SSH between this Mac and Timothy's, using keys only (no passwords), through Tailscale."
read -r -p "Is this your PERSONAL Mac (not a government computer)? [y/N] " a
[[ "$a" =~ ^[Yy]$ ]] || { echo "Stopped. Nothing was changed."; exit 1; }

say "1/7  Getting the latest files from GitHub"
git -C "$REPO" pull --ff-only -q && ok "up to date" || warn "couldn't pull; using the files already here"

say "2/7  Asking for your Mac password once (needed to change sharing settings)"
sudo -v

say "3/7  Letting Timothy's key in"
KEY=$(grep -m1 '^ssh-' "$REPO/ssh/timothy.pub" 2>/dev/null || echo "$FALLBACK_KEY")
mkdir -p ~/.ssh && chmod 700 ~/.ssh
touch ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys
grep -v "$KEY_TAG" ~/.ssh/authorized_keys > ~/.ssh/authorized_keys.tmp || true
echo "$KEY" >> ~/.ssh/authorized_keys.tmp && mv ~/.ssh/authorized_keys.tmp ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys
ok "Timothy's key is in ~/.ssh/authorized_keys"

say "4/7  Keys only (no passwords over SSH), Remote Login on for $ME only"
if grep -q '^Include /etc/ssh/sshd_config.d/' /etc/ssh/sshd_config 2>/dev/null; then
  printf 'PasswordAuthentication no\nKbdInteractiveAuthentication no\nPermitRootLogin no\n' | sudo tee "$DROPIN" >/dev/null
  if sudo /usr/sbin/sshd -t; then ok "password logins over SSH are off"; else sudo rm -f "$DROPIN"; warn "sshd rejected the setting; left the default"; fi
fi
sudo dseditgroup -o create -q com.apple.access_ssh 2>/dev/null || true
sudo dseditgroup -o edit -a "$ME" -t user com.apple.access_ssh 2>/dev/null || true
remote_login_on || true
if sshd_running; then
  sudo launchctl kickstart -k system/com.openssh.sshd >/dev/null 2>&1 || true
  ok "Remote Login is on"
else
  warn "macOS blocked turning it on from Terminal. Opening the setting:"
  warn "turn on 'Remote Login', click (i), set 'Allow access for' to 'Only these users' -> $ME."
  open "x-apple.systempreferences:com.apple.Sharing-Settings.extension" || true
  read -r -p "    Press Enter once Remote Login is on... " _
fi

say "5/7  Tailscale"
if [ ! -x "$TS" ]; then
  if command -v brew >/dev/null 2>&1; then brew install --cask tailscale-app
  else warn "Install Tailscale from the page that just opened, then run this again."; open "https://tailscale.com/download/mac"; exit 1; fi
fi
open -a Tailscale || true
for i in $(seq 1 60); do
  "$TS" ip -4 >/dev/null 2>&1 && break
  [ "$i" = 1 ] && echo "    Log in to Tailscale from its menu-bar icon (personal account). Waiting up to 5 minutes..."
  sleep 5
done
TSIP=$("$TS" ip -4 2>/dev/null | head -1 || true)
TSNAME=$("$TS" status --self=true --peers=false 2>/dev/null | awk 'NR==1{print $2}' || true)
[ -n "$TSIP" ] && ok "Tailscale connected: $TSNAME $TSIP" || warn "Tailscale isn't logged in yet; run this again after logging in"

say "6/7  Making your own key (so you can SSH to Timothy too)"
if [ -f "$MY_KEY" ]; then ok "already have $MY_KEY"
else ssh-keygen -q -t ed25519 -N "" -C "mason-to-timothy" -f "$MY_KEY"; ok "made $MY_KEY"; fi
if [ -f "$REPO/ssh/timothy-host.txt" ]; then
  T_HOST=$(grep '^host=' "$REPO/ssh/timothy-host.txt" | cut -d= -f2-); T_USER=$(grep '^user=' "$REPO/ssh/timothy-host.txt" | cut -d= -f2-)
  upsert_block ~/.ssh/config timothy "Host timothy
    HostName $T_HOST
    User $T_USER
    IdentityFile $MY_KEY
    IdentitiesOnly yes"
  chmod 600 ~/.ssh/config; ok "'ssh timothy' is set up"
else
  ok "Timothy hasn't shared his address yet; run this again after he does to get 'ssh timothy'"
fi

say "7/7  Uploading your PUBLIC key and Tailscale address to GitHub (no secrets)"
cp "$MY_KEY.pub" "$REPO/ssh/mason.pub"
printf 'user=%s\nhost=%s\nname=%s\n' "$ME" "${TSIP:-unknown}" "${TSNAME:-unknown}" > "$REPO/ssh/mason-host.txt"
BEFORE=$(git -C "$REPO" rev-parse HEAD)
git -C "$REPO" add ssh/mason.pub ssh/mason-host.txt
if git -C "$REPO" diff --cached --quiet; then ok "GitHub already has these"
elif git -C "$REPO" -c user.name="${GIT_AUTHOR_NAME:-Mason Kohuth}" -c user.email="${GIT_AUTHOR_EMAIL:-noreply@users.noreply.github.com}" \
       commit -q -m "Add Mason's SSH public key and Tailscale address" && git -C "$REPO" push -q; then
  ok "uploaded: Timothy can pick it up now"
elif command -v gh >/dev/null 2>&1 && gh auth status >/dev/null 2>&1 && \
     { printf 'Posted by tools/enable-ssh.sh. Public key and Tailscale address only, no secrets.\n\n```\n'; \
       cat "$REPO/ssh/mason.pub" "$REPO/ssh/mason-host.txt"; printf '```\n'; } | \
     gh issue create -R tasmall17/mason-recruiting-site --title "SSH key from Mason" --body-file - >/dev/null; then
  git -C "$REPO" reset -q --soft "$BEFORE" 2>/dev/null || true   # keep the files, drop the local commit that couldn't be pushed
  ok "no push access, so posted it as a GitHub issue instead: Timothy can pick it up now"
else
  warn "couldn't upload to GitHub. Copied the info to your clipboard: text it to Timothy."
  { cat "$REPO/ssh/mason.pub"; cat "$REPO/ssh/mason-host.txt"; } | pbcopy
fi

echo
echo "==================== DONE ===================="
echo "  Mac username:   $ME"
echo "  Tailscale:      ${TSNAME:-?}  ${TSIP:-?}"
echo "=============================================="
echo "Last step (2 min): on the Tailscale page that's opening, click '...' next to this Mac -> Share ->"
echo "send it to the email Timothy gives you. Turn everything off later with: bash tools/enable-ssh.sh --undo"
open "https://login.tailscale.com/admin/machines" || true
