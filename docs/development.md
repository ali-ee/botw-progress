# Development

## Run from source

Needs Python 3.10+. Double-click `start.bat` (Linux: `sh start.sh`), or:

```
pip install -r requirements.txt   # texture2ddecoder and Pillow, to draw the map from the game's textures
python server.py                  # opens the app window (or http://localhost:8788/) and walks you through setup
```

Options: `--save-dir DIR` reads saves from another folder (one with `<slot>/game_data.sav`), `--port`, `--browser`,
`--no-browser`. `BOTW_DIR` points the folder search at your Savage Wind data folder.

Building a single-file app: `build_exe.bat` (Windows) or `sh build_linux.sh` (Linux).

## Game data stays out of the repository

Everything the app shows about the game is extracted from the user's own game files at setup, into `assets/`, which
is never committed. Nothing derived from the game goes in the repository, not even small tables. The rules, and what
to bump when the build's output changes (`DATA_VERSION`, `TILES_VERSION`), are in [`CLAUDE.md`](../CLAUDE.md). What
is read from where: [How it works](how-it-works.md).

Test changes against real game files in a scratch folder (`python server.py --port 8791 --save-dir <saves>` from a
copy of the app), and never commit what is built from them.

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
(`tools/set_version.py` writes it into `paths.py`), then semantic-release:

- adds the release's changes to [`CHANGELOG.md`](../CHANGELOG.md) and commits it to `main` as
  `chore(release): <version> [skip ci]`;
- tags that commit `v<version>` and publishes the GitHub release with both files;
- appends the downloads and documentation links from `tools/release_notes.py` to the release page.

Don't tag by hand and don't edit `CHANGELOG.md`. After a release, `git pull --rebase` before pushing again: `main`
has the changelog commit. `VERSION` in `paths.py` is only set in the build; the one committed (0.4.1) is what running
from source shows.
