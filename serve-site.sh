#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [[ -x "$REPO_ROOT/.venv/bin/python" ]]; then
  export PATH="$REPO_ROOT/.venv/bin:$PATH"
fi
SITE_DIR="$REPO_ROOT/site"
PORT="${PORT:-4321}"
MODE="dev"
WATCH_SYNC=1
WATCH_SYNC_PID=""

usage() {
  cat <<EOF
Usage: $(basename "$0") [--preview] [--no-watch-sync] [--port PORT]

Serve the Astro companion site and print the local URL.

  --preview        Build site/dist/ first, then serve a production-like preview
  --no-watch-sync  Dev only: do not re-run incremental npm run sync on metadata edits
  --port PORT      Port number (default: 4321)

Dev mode runs npm run sync once at start, then watches repo inputs and syncs again
when they change (field news, predictions, chapters, memes, etc.). Astro hot-reloads
generated cards without restarting this script.

Steps whose inputs are unchanged are skipped. STEP_STAMP_FORCE=1 rebuilds them.

Examples:
  $(basename "$0")
  $(basename "$0") --preview
  $(basename "$0") --no-watch-sync
  PORT=3000 $(basename "$0")
  STEP_STAMP_FORCE=1 $(basename "$0")
EOF
}

stop_watch_sync() {
  if [[ -n "${WATCH_SYNC_PID}" ]] && kill -0 "${WATCH_SYNC_PID}" 2>/dev/null; then
    kill "${WATCH_SYNC_PID}" 2>/dev/null || true
    wait "${WATCH_SYNC_PID}" 2>/dev/null || true
  fi
  WATCH_SYNC_PID=""
}

stop_previous_serves() {
  local p
  for p in "$PORT" 4321 4322 4323 4324 4325 8765 8766 8767; do
    if lsof -ti :"$p" >/dev/null 2>&1; then
      echo "Stopping previous server on port ${p}..."
      lsof -ti :"$p" | xargs kill -9 2>/dev/null || true
    fi
  done
  pkill -f "${SITE_DIR}.*astro (dev|preview)" 2>/dev/null || true
  pkill -f "scripts/watch-metadata-sync.mjs" 2>/dev/null || true
  sleep 0.2
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --preview)
      MODE="preview"
      shift
      ;;
    --no-watch-sync)
      WATCH_SYNC=0
      shift
      ;;
    --watch-sync)
      WATCH_SYNC=1
      shift
      ;;
    --port)
      PORT="$2"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

if [[ ! -d "$SITE_DIR" ]]; then
  echo "site/ directory not found at $SITE_DIR" >&2
  exit 1
fi

cd "$SITE_DIR"

if [[ ! -d node_modules ]]; then
  echo "Installing site dependencies..."
  npm install
fi

stop_previous_serves

# Chapter demo backends (UAD coalition board) for /chapter-demos/ proxy
# shellcheck source=scripts/demo-backends.sh
source "$REPO_ROOT/scripts/demo-backends.sh"
cleanup() {
  stop_watch_sync
  stop_demo_backends
}
trap cleanup EXIT INT TERM
start_demo_backends

export ASTRO_TELEMETRY_DISABLED=1

URL="http://localhost:${PORT}/"

echo
echo "Companion site URL:"
echo "  ${URL}"
echo "Example chapter:"
echo "  ${URL}book/ch06/"
echo "Chapter demos (integrated):"
echo "  ${URL}demos/"
echo "  ${URL}chapter-demos/ch16-value-bundle-simulator/"
echo "  ${URL}chapter-demos/ch01-scaffold-misuse/  (static + LLM API proxied to :8767 when backend running)"
echo "  ${URL}chapter-demos/ch09-uad-coalition-board/  (proxied to backend :8766)"
echo

if [[ "$MODE" == "preview" ]]; then
  npm run build
  exec npx astro preview --port "$PORT" --host 127.0.0.1
fi

npm run sync

if [[ "$WATCH_SYNC" == "1" ]]; then
  echo "Watch-sync: metadata edits trigger incremental npm run sync (--no-watch-sync to disable)."
  node scripts/watch-metadata-sync.mjs &
  WATCH_SYNC_PID=$!
fi

python3 "$REPO_ROOT/scripts/step_stamp.py" run local-sitemap \
  --input site/src \
  --input site/astro.config.mjs \
  --input site/package.json \
  --input site/package-lock.json \
  --output site/public/sitemap-0.xml \
  --output site/public/sitemap-index.xml \
  --cwd "$SITE_DIR" \
  -- npm run build:local-sitemap
exec npx astro dev --port "$PORT" --host 127.0.0.1
