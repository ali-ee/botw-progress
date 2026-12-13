#!/bin/sh
# Run BotW Progress Map from source on Linux. The page walks you through setup on first start.
# Needs uv (https://docs.astral.sh/uv/): it gets the right Python and the packages (pyproject.toml, uv.lock) into
# .venv on the first start.
set -e
cd "$(dirname "$0")"
if ! command -v uv >/dev/null 2>&1; then
  echo "BotW Progress Map runs from source with uv: https://docs.astral.sh/uv/getting-started/installation/" >&2
  exit 1
fi
exec uv run botw-progress "$@"
