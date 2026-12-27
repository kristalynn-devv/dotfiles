#!/usr/bin/env bash
# Run Cursor's agent headless on a brief, inside a git worktree, and keep its JSON result.
# usage: dispatch.sh --workspace <dir> --brief <file> --out <file.json> [--model <name>] [--resume <session>] [--ask]
#   --ask     read-only question (--mode ask, no --force)
#   default   build: --force inside the workspace (writes and shell commands without prompts)
set -euo pipefail

AGENT="${CURSOR_AGENT:-$HOME/.local/bin/cursor-agent}"
workspace="" brief="" out="" model="" resume="" ask=0
while [ $# -gt 0 ]; do
  case "$1" in
    --workspace) workspace="$2"; shift 2 ;;
    --brief) brief="$2"; shift 2 ;;
    --out) out="$2"; shift 2 ;;
    --model) model="$2"; shift 2 ;;
    --resume) resume="$2"; shift 2 ;;
    --ask) ask=1; shift ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done

[ -x "$AGENT" ] || { echo "cursor-agent not found at $AGENT (install: curl https://cursor.com/install -fsS | bash)" >&2; exit 3; }
[ -n "$workspace" ] && [ -n "$brief" ] && [ -n "$out" ] || { echo "need --workspace, --brief and --out" >&2; exit 2; }
[ -f "$brief" ] || { echo "brief not found: $brief" >&2; exit 2; }
git -C "$workspace" rev-parse --is-inside-work-tree >/dev/null 2>&1 || { echo "not a git work tree: $workspace" >&2; exit 2; }
"$AGENT" status 2>&1 | grep -qi "not logged in" && { echo "cursor-agent is not logged in: the user runs 'cursor-agent login' (or exports CURSOR_API_KEY)" >&2; exit 4; }

args=(-p --trust --output-format json --workspace "$workspace")
if [ "$ask" = 1 ]; then args+=(--mode ask); else args+=(--force); fi
[ -n "$model" ] && args+=(--model "$model")
[ -n "$resume" ] && args+=(--resume "$resume")

base=$(git -C "$workspace" rev-parse HEAD 2>/dev/null || true)
echo "dispatch: workspace=$workspace base=$(git -C "$workspace" log --oneline -1) mode=$([ "$ask" = 1 ] && echo ask || echo build)" >&2
status=0
"$AGENT" "${args[@]}" "$(cat "$brief")" > "$out" || status=$?
# the files the build changed, for the Stop hook that asks for a look at changed screens (claude/hooks/ui-look-check.py)
if [ "$ask" = 0 ] && [ -n "$base" ] && [ -n "${CLAUDE_CODE_SESSION_ID:-}" ]; then
  mkdir -p "$HOME/.claude/state/ui-changed"
  { git -C "$workspace" diff --name-only "$base"; git -C "$workspace" ls-files --others --exclude-standard; } \
    >> "$HOME/.claude/state/ui-changed/$CLAUDE_CODE_SESSION_ID" 2>/dev/null || true
fi
echo "dispatch: exit=$status · result in $out" >&2
exit $status
