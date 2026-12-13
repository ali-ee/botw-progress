# CLAUDE.md

## Rule: all game data is extracted from the user's own game files

Positions, names, text, save flag names and hashes, icons, map tiles and photos are all read from the user's game
files at setup (`build_mapdata.py`, `build_quests.py`, `build_outfits.py`, `build_icons.py`, `maptiles.py`, all in
`src/botw_progress/`) into `assets/`, which is never committed. Nothing derived from the game goes in the repository, not even small tables.

- Never hard-code game data (positions, place or item names, flag names, CRC32 hashes) in Python, `web/app.js`,
  JSON or anywhere. Find where the game keeps it (placed actors, `Static.smubin`, `Location.smubin`,
  `gamedata.ssarc`, message files...) and extract it in the `build_*.py` step, so it comes out in the user's language.
- Taking a feature from a fork that hard-codes such data (e.g. Hyrule Compass's chest and shrine hints, Hinox
  necklaces, Stables, Goddess Statues and cooking pots in `app.js`): take the idea, rebuild the data from the game
  files; their comments usually say how it was found.
- Allowed in source: how to find things (actor name patterns, parameter names, paths in the game files) and the
  app's own words (`web/i18n/`, short hints written for this app).
- Changing what the build writes: bump `DATA_VERSION` (`server.py`, map data, quests, outfits) or `TILES_VERSION` (`maptiles.py`,
  tiles) so existing installs rebuild.
- Test against real game files in a scratch folder; never commit what is built from them (`assets/`, extracted
  files, test output).

## Python

- Packages with [uv](https://docs.astral.sh/uv/): `pyproject.toml` + `uv.lock` (commit both), `uv add` / `uv remove`
  to change them, `uv run` to run anything (`uv run botw-progress`, `uv run --group build pyinstaller`). No pip, no
  requirements files.
- Code passes `uv run ruff check`, `uv run ruff format --check`, `uv run ty check` and `uv run pytest` (config in
  `pyproject.toml`, run by `.github/workflows/check.yml`). Fix what they report rather than silencing it; a `noqa`
  or `ty: ignore` says why.
- Tests go in `tests/` and use made-up data in `tmp_path`: never game files, real saves or anything built from them.

## Docs

- `README.md` stays short (what it is, features in a line each, get started, links, thanks); the detail goes in
  `docs/` (`features.md`, `live.md`, `how-it-works.md`, `development.md`, `forks.md`).
- `CHANGELOG.md` is written by semantic-release from the commit messages: never edit it by hand.
