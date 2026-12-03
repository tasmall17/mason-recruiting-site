#!/bin/bash
# Timothy's side: pick up what Mason's enable-ssh.sh uploaded and set up "ssh mason".
#
#   bash tools/pickup-mason.sh                 # Timothy -> Mason only
#   bash tools/pickup-mason.sh --let-mason-in  # ALSO let Mason SSH into this Mac (turns on Remote Login here,
#                                              # adds his key, uploads this Mac's Tailscale address for him)
#   bash tools/pickup-mason.sh --undo          # remove "ssh mason" and Mason's key from this Mac
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
MY_KEY="$HOME/.ssh/mason_mac"           # Timothy's key for Mason's Mac (public half is ssh/timothy.pub)
MASON_TAG='mason-to-timothy'
TS=$(command -v tailscale || echo /Applications/Tailscale.app/Contents/MacOS/Tailscale)

say()  { printf '\n\033[1;33m==> %s\033[0m\n' "$*"; }
ok()   { printf '    \033[32mOK\033[0m  %s\n' "$*"; }
warn() { printf '    \033[31m!!\033[0m  %s\n' "$*"; }
upsert_block() {
  local f="$1" name="$2" content="$3" tmp; touch "$f"; tmp=$(mktemp)
  awk -v b="# >>> $name (managed by mason-recruiting-site)" -v e="# <<< $name" '$0==b{s=1;next} $0==e{s=0;next} !s{print}' "$f" > "$tmp"
  printf '%s\n%s\n%s\n' "# >>> $name (managed by mason-recruiting-site)" "$content" "# <<< $name" >> "$tmp"; mv "$tmp" "$f"
}
remove_block() {
  local f="$1" name="$2" tmp; [ -f "$f" ] || return 0; tmp=$(mktemp)
  awk -v b="# >>> $name (managed by mason-recruiting-site)" -v e="# <<< $name" '$0==b{s=1;next} $0==e{s=0;next} !s{print}' "$f" > "$tmp"; mv "$tmp" "$f"
}

if [ "${1:-}" = "--undo" ]; then
  remove_block ~/.ssh/config mason && ok "'ssh mason' removed"
  if [ -f ~/.ssh/authorized_keys ]; then
    grep -v "$MASON_TAG" ~/.ssh/authorized_keys > ~/.ssh/authorized_keys.tmp || true
    mv ~/.ssh/authorized_keys.tmp ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys && ok "Mason's key removed from this Mac"
  fi
  echo "Remote Login on this Mac was left as is: System Settings > General > Sharing."
  exit 0
fi

say "Getting Mason's upload from GitHub"
git -C "$REPO" pull --ff-only -q
if [ ! -f "$REPO/ssh/mason-host.txt" ]; then
  # No push access on Mason's side: his script posts the same info as a GitHub issue instead.
  BODY=$(gh issue list -R tasmall17/mason-recruiting-site --state open --search "SSH key from Mason in:title" --json body -q '.[0].body' 2>/dev/null || true)
  if [ -n "$BODY" ]; then
    printf '%s\n' "$BODY" | grep -m1 '^ssh-' > "$REPO/ssh/mason.pub"
    printf '%s\n' "$BODY" | grep -E '^(user|host|name)=' > "$REPO/ssh/mason-host.txt"
    ok "picked up Mason's key from the GitHub issue"
  else
    warn "Mason hasn't uploaded yet (no ssh/mason-host.txt and no issue). Run this again after he does."; exit 1
  fi
fi
M_HOST=$(grep '^host=' "$REPO/ssh/mason-host.txt" | cut -d= -f2-); M_USER=$(grep '^user=' "$REPO/ssh/mason-host.txt" | cut -d= -f2-)
[ "$M_HOST" != unknown ] || { warn "Mason's Tailscale wasn't logged in when he ran it. Ask him to log in and run it again."; exit 1; }
ok "Mason: $M_USER @ $M_HOST"

say "Setting up 'ssh mason'"
[ -f "$MY_KEY" ] || { warn "missing $MY_KEY (Timothy's key)"; exit 1; }
upsert_block ~/.ssh/config mason "Host mason
    HostName $M_HOST
    User $M_USER
    IdentityFile $MY_KEY
    IdentitiesOnly yes"
chmod 600 ~/.ssh/config
if ssh -o BatchMode=yes -o ConnectTimeout=8 -o StrictHostKeyChecking=accept-new mason true 2>/dev/null; then
  ok "ssh mason works"
else
  warn "can't connect yet. Usually: Mason hasn't shared his Mac in Tailscale, or you haven't accepted the share."
fi

if [ "${1:-}" = "--let-mason-in" ]; then
  say "Letting Mason SSH into THIS Mac"
  KEY=$(grep -m1 '^ssh-' "$REPO/ssh/mason.pub")
  mkdir -p ~/.ssh && chmod 700 ~/.ssh && touch ~/.ssh/authorized_keys
  grep -v "$MASON_TAG" ~/.ssh/authorized_keys > ~/.ssh/authorized_keys.tmp || true
  echo "$KEY" >> ~/.ssh/authorized_keys.tmp && mv ~/.ssh/authorized_keys.tmp ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys
  ok "Mason's key added"
  sudo systemsetup -setremotelogin on >/dev/null 2>&1 || sudo launchctl load -w /System/Library/LaunchDaemons/ssh.plist >/dev/null 2>&1 || \
    warn "turn on Remote Login yourself: System Settings > General > Sharing"
  T_IP=$("$TS" ip -4 2>/dev/null | head -1)
  printf 'user=%s\nhost=%s\n' "$(whoami)" "$T_IP" > "$REPO/ssh/timothy-host.txt"
  git -C "$REPO" add ssh/timothy-host.txt
  git -C "$REPO" diff --cached --quiet || { git -C "$REPO" commit -q -m "Add Timothy's Tailscale address for Mason" && git -C "$REPO" push -q; }
  ok "uploaded this Mac's address. Mason runs enable-ssh.sh again to get 'ssh timothy', and you share this Mac with him in Tailscale."
fi
