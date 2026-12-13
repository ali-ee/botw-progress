@echo off
rem Run BotW Progress Map from source. The page walks you through setup on first start.
rem Needs uv (https://docs.astral.sh/uv/): it gets the right Python and the packages (pyproject.toml, uv.lock)
rem into .venv on the first start.
cd /d "%~dp0"
where uv >nul 2>nul || (echo BotW Progress Map runs from source with uv: https://docs.astral.sh/uv/getting-started/installation/ & exit /b 1)
uv run botw-progress %*
