#!/bin/sh
# Builds dist/BotWProgressMap-linux-x86_64 (one file). Needs uv (https://docs.astral.sh/uv/), which gets the Python
# and packages from pyproject.toml / uv.lock, with PyInstaller from the build group. The Linux build shows the map in
# the browser, so pywebview is left out of the binary. Build on the oldest system you want to support: the binary
# needs that system's glibc or newer.
set -e
cd "$(dirname "$0")"
uv run --locked --group build pyinstaller --noconfirm --clean --onefile \
  --name BotWProgressMap-linux-x86_64 \
  --add-data "src/botw_progress/web:web" \
  --hidden-import texture2ddecoder \
  --hidden-import PIL.WebPImagePlugin --hidden-import PIL.PngImagePlugin \
  --hidden-import segno --hidden-import certifi --exclude-module webview \
  src/botw_progress/__main__.py
echo
echo "Built: $(pwd)/dist/BotWProgressMap-linux-x86_64"
