#!/usr/bin/env bash
# Install the modern-ui-ux skill for Claude Code (personal scope).
#   ./install.sh            symlink skill into ~/.claude/skills (updates with git pull)
#   ./install.sh --copy     copy instead of symlink
#   ./install.sh --always   also add a rule to ~/.claude/CLAUDE.md so Claude always uses it for design work
#   ./install.sh --uninstall
set -euo pipefail
REPO="$(cd "$(dirname "$0")" && pwd)"
SRC="$REPO/skills/modern-ui-ux"
DEST_DIR="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills"
DEST="$DEST_DIR/modern-ui-ux"
CLAUDE_MD="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/CLAUDE.md"
MARK="<!-- modern-ui-ux-skill -->"
MODE=link; ALWAYS=0

for a in "$@"; do
  case "$a" in
    --copy) MODE=copy ;;
    --always) ALWAYS=1 ;;
    --uninstall)
      rm -rf "$DEST"
      if [ -f "$CLAUDE_MD" ]; then
        tmp="$(mktemp)"; awk -v m="$MARK" '$0==m{skip=!skip; next} !skip' "$CLAUDE_MD" > "$tmp" && mv "$tmp" "$CLAUDE_MD"
      fi
      echo "Uninstalled modern-ui-ux."; exit 0 ;;
    *) echo "Unknown option: $a"; exit 2 ;;
  esac
done

mkdir -p "$DEST_DIR"
rm -rf "$DEST"
if [ "$MODE" = copy ]; then cp -R "$SRC" "$DEST"; else ln -s "$SRC" "$DEST"; fi
echo "Installed skill -> $DEST ($MODE)"

if [ "$ALWAYS" = 1 ] && ! grep -qF "$MARK" "$CLAUDE_MD" 2>/dev/null; then
  cat >> "$CLAUDE_MD" <<RULE

$MARK
## UI/UX design
For any task that designs, builds, restyles or reviews a user interface (web, mobile, components, dashboards, landing pages, forms, AI/chat UIs, design systems, "make it look better"), always load and follow the \`modern-ui-ux\` skill before writing UI code or giving design feedback. An existing project design system takes precedence over the skill's default tokens.
$MARK
RULE
  echo "Added always-on rule to $CLAUDE_MD"
fi
echo "Restart Claude Code (or start a new session) to pick it up. Check with /skills."
