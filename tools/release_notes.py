"""The part of the release notes that is the same in every release: downloads, where to start, the docs and the
build it came from. semantic-release puts it under the changes it lists from the commits (.releaserc.json,
@semantic-release/exec generateNotesCmd).

    python tools/release_notes.py 0.5.0
"""
import os
import sys

DOWNLOADS = [
    ('Windows', 'BotWProgressMap.exe', 'double-click it (the exe isn\'t code-signed: *More info* → *Run anyway*)'),
    ('Linux, Steam Deck', 'BotWProgressMap-linux-x86_64', '`chmod +x` it and run it; the map opens in your browser'),
]


def repo_url():
    server = os.environ.get('GITHUB_SERVER_URL', 'https://github.com')
    return f"{server}/{os.environ.get('GITHUB_REPOSITORY', 'coenraadhuman/botw-progress')}"


def render(version):
    url = repo_url()
    lines = [
        '### Download',
        '',
        '| System | File | Then |',
        '| --- | --- | --- |',
        *(f'| {system} | [`{name}`]({url}/releases/download/v{version}/{name}) | {then} |'
          for system, name, then in DOWNLOADS),
        '',
        'First time? You need Savage Wind set up with your game files (game 1.9.0). The app builds its map from them: '
        f'[Get started]({url}#get-started). Updating keeps your settings; the app rebuilds its data from your game '
        'files once if this version needs it.',
        '',
        '### Documentation',
        '',
        f'- [README]({url}/blob/v{version}/README.md): setup, portable mode, running from source',
        f'- [Progress log]({url}/blob/v{version}/docs/PROGRESS.md): what was tested and what is next',
    ]
    run_id, sha = os.environ.get('GITHUB_RUN_ID'), os.environ.get('GITHUB_SHA')
    if run_id or sha:
        lines += ['', '### Build', '']
        if run_id:
            lines.append(f'- Workflow run: {url}/actions/runs/{run_id}')
        if sha:
            lines.append(f'- Commit: `{sha}`')
    return '\n'.join(lines) + '\n'


if __name__ == '__main__':
    sys.stdout.write(render(sys.argv[1]))
