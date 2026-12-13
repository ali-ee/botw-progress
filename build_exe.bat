@echo off
rem Builds dist\BotWProgressMap.exe (one file, no console window). Needs uv (https://docs.astral.sh/uv/), which gets
rem the Python and packages from pyproject.toml / uv.lock, with PyInstaller from the build group.
cd /d "%~dp0"
uv run --locked --group build pyinstaller --noconfirm --clean --onefile --windowed ^
  --name BotWProgressMap --icon app.ico ^
  --add-data "src/botw_progress/web;web" ^
  --hidden-import texture2ddecoder --hidden-import PIL.WebPImagePlugin --hidden-import PIL.PngImagePlugin ^
  --hidden-import webview --collect-all webview --hidden-import segno --hidden-import certifi ^
  src/botw_progress/__main__.py || goto :fail
echo.
echo Built: %~dp0dist\BotWProgressMap.exe
goto :eof
:fail
echo Build failed.
exit /b 1
