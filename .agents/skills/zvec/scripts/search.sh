#!/usr/bin/env bash
set -euo pipefail

# Keep the package and model cache outside the synced vault.
script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
vault_root=$(cd -- "$script_dir/../../../.." && pwd -P)
runtime_dir="${XDG_DATA_HOME:-$HOME/.local/share}/obsidian-template-search"
export ZVEC_GREP_HOME="${XDG_CACHE_HOME:-$HOME/.cache}/obsidian-template-search"
export ZVEC_GREP_MODEL_CACHE="$ZVEC_GREP_HOME/models"
export ZVEC_GREP_MODE=direct
cli="$runtime_dir/node_modules/@zvec/zvec-grep/dist/cli/index.js"

command=${1:-help}
if (($#)); then shift; fi
if ! command -v node >/dev/null || ! node -e 'process.exit(Number(process.versions.node.split(".")[0]) >= 22 ? 0 : 1)'; then
  echo 'Node.js 22 or newer must be on PATH.' >&2
  exit 1
fi

if [[ "$command" == setup ]]; then
  mkdir -p -- "$runtime_dir"
  cp -- "$script_dir/../runtime/package.json" "$script_dir/../runtime/package-lock.json" "$runtime_dir/"
  npm ci --prefix "$runtime_dir" --no-audit --no-fund
  exec node "$cli" version
fi
if [[ ! -f "$cli" ]]; then
  echo "Run: bash \"$script_dir/search.sh\" setup" >&2
  exit 1
fi

cd -- "$vault_root"
case "$command" in
  index)
    # Explicit model and scope also make a first build reproducible.
    exec node "$cli" index "$vault_root" "$@" --mode direct \
      --embedding local/potion-multilingual-128m --device cpu \
      --embedding-concurrency 2 --max-filesize 8M \
      -g '0-Draft/**/*.md' -g '1-Knowledge/**/*.md' \
      -g '2-Notes/**/*.md' -g '3-Projects/**/*.md' \
      -g '4-Archive/**/*.md' \
      -g 'Appendix/**/*.md' -g 'Templates/**/*.md' \
      -g 'Day Planners/**/*.md' -g 'Homepage.md' \
      -g '!Appendix/System/**' -g '!Appendix/_Review/**' \
      -g '!**/node_modules/**' -g '!**/venv/**' -g '!**/vector_db/**'
    ;;
  query)
    exec node "$cli" query "$@" --mode direct
    ;;
  status)
    exec node "$cli" status "$vault_root" "$@" --mode direct
    ;;
  version|help)
    exec node "$cli" "$command" "$@"
    ;;
  *)
    echo 'Usage: search.sh setup|index|query|status|version|help [options]' >&2
    exit 2
    ;;
esac
