#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET=""
MODE="strict"

usage() {
  echo "Usage: $0 --target <project-dir> [--mode strict|lite]"
  exit 1
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      TARGET="${2:-}"
      shift 2
      ;;
    --mode)
      MODE="${2:-}"
      shift 2
      ;;
    -h|--help)
      usage
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage
      ;;
  esac
done

if [[ -z "$TARGET" ]]; then
  echo "Error: --target is required." >&2
  usage
fi

if [[ "$MODE" != "strict" && "$MODE" != "lite" ]]; then
  echo "Error: --mode must be 'strict' or 'lite'." >&2
  exit 1
fi

mkdir -p "$TARGET"
TARGET="$(cd "$TARGET" && pwd)"

if [[ -e "$TARGET/.agents" ]]; then
  echo "Error: $TARGET/.agents already exists. Remove or back it up first." >&2
  exit 1
fi

cp -r "$SCRIPT_DIR/.agents" "$TARGET/.agents"
mkdir -p "$TARGET/plan/archive"
touch "$TARGET/plan/archive/.gitkeep"

if [[ ! -e "$TARGET/AGENTS.md" ]]; then
  if [[ "$MODE" == "lite" ]]; then
    cp "$SCRIPT_DIR/presets/lite-mvp/AGENTS.md" "$TARGET/AGENTS.md"
  else
    cp "$SCRIPT_DIR/AGENTS.md" "$TARGET/AGENTS.md"
  fi
fi

if [[ ! -d "$TARGET/architecture" ]]; then
  mkdir -p "$TARGET/architecture"
  cp "$SCRIPT_DIR/architecture/overview.md" "$TARGET/architecture/overview.md"
  if [[ "$MODE" == "lite" ]]; then
    cp "$SCRIPT_DIR/presets/lite-mvp/rule.md" "$TARGET/architecture/rule.md"
  else
    cp "$SCRIPT_DIR/architecture/rule.md" "$TARGET/architecture/rule.md"
  fi
fi

if [[ ! -e "$TARGET/.gitignore" ]]; then
  cp "$SCRIPT_DIR/.gitignore" "$TARGET/.gitignore"
elif ! grep -qE '(^|/)\.worktrees(/|$)' "$TARGET/.gitignore"; then
  printf '\n# AI Agent Framework worktrees\n.worktrees/\n' >> "$TARGET/.gitignore"
fi

echo "Initialized AI Agent Framework V2 ($MODE mode) at: $TARGET"
echo "Next: Open your AI agent and run the 'bootstrap' skill to customize AGENTS.md and architecture/."
