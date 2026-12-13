# Development

## Run from source

Needs [uv](https://docs.astral.sh/uv/getting-started/installation/). It gets the Python in `.python-version` and
the packages in `pyproject.toml` (pinned in `uv.lock`) into `.venv` on the first run. Double-click `start.bat`
(Linux: `sh start.sh`), or:

```
uv run botw-progress    # opens the app window (or http://localhost:8788/) and walks you through setup
```

The code is the `botw_progress` package in `src/botw_progress/` (the page in its `web/` folder); `uv run botw-progress`
and `uv run python -m botw_progress` start the same app. Running from source keeps its data (`assets/`, settings,
log) in the repository folder.

Options: `--save-dir DIR` reads saves from another folder (one with `<slot>/game_data.sav`), `--port`, `--browser`,
`--no-browser`. `BOTW_DIR` points the folder search at your Savage Wind data folder.

Packages: `uv add <package>` (or `uv remove`) changes `pyproject.toml` and `uv.lock` together; commit both.
`uv lock --upgrade` moves the pins to the newest versions.

Before committing, run the checks (settings in `pyproject.toml`); the Check workflow runs the same on every push
and pull request:

```
uv run ruff check --fix     # lint (Ruff)
uv run ruff format          # format: 120 columns, single quotes
uv run ty check             # types (ty), for Windows and Linux code alike
uv run pytest --cov         # tests in tests/, with coverage
```

Tests never use the game's files or a real save: they build what they need in a temporary folder from made-up
values.

Building a single-file app: `build_exe.bat` (Windows) or `sh build_linux.sh` (Linux). Both run PyInstaller from the
`build` dependency group with `uv run --locked`.

## Game data stays out of the repository

Everything the app shows about the game is extracted from the user's own game files at setup, into `assets/`, which
is never committed. Nothing derived from the game goes in the repository, not even small tables. The rules, and what
to bump when the build's output changes (`DATA_VERSION`, `TILES_VERSION`), are in [`CLAUDE.md`](../CLAUDE.md). What
is read from where: [How it works](how-it-works.md).

Test changes against real game files in a scratch folder (`uv run botw-progress --port 8791 --save-dir <saves>` from a
copy of the repository), and never commit what is built from them.

## Releases

Releases are made by [semantic-release](https://github.com/semantic-release/semantic-release) from the commit
messages, so write them as [Conventional Commits](https://www.conventionalcommits.org/):

| Commit | Release |
|---|---|
| `feat: …` | minor version |
| `fix: …`, `perf: …` | patch |
| `feat!: …` or a `BREAKING CHANGE:` footer | major |
| `docs:`, `chore:`, `ci:`, `refactor:`, `test:`, `build:` | none |

On every push to `main`, `.github/workflows/release.yml` works out the next version, builds both apps with it
(`tools/set_version.py` writes it into `src/botw_progress/paths.py`, `pyproject.toml` and `uv.lock`), then semantic-release:

- adds the release's changes to [`CHANGELOG.md`](../CHANGELOG.md) and commits it to `main` as
  `chore(release): <version> [skip ci]`;
- tags that commit `v<version>` and publishes the GitHub release with both files;
- appends the downloads and documentation links from `tools/release_notes.py` to the release page.

Don't tag by hand and don't edit `CHANGELOG.md`. After a release, `git pull --rebase` before pushing again: `main`
has the changelog commit. The version in `paths.py` and `pyproject.toml` is only set in the build; the one committed
(0.4.1) is what running from source shows.
