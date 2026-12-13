# PyInstaller build of the app for the system it runs on (PyInstaller can't build for another one):
#
#     uv run --locked --group build pyinstaller --noconfirm --clean botw-progress.spec
#
# Windows: dist/BotWProgressMap.exe, one file, the map in its own window.
# Linux:   dist/BotWProgressMap-linux-<arch>, one file, and dist/BotWProgressMap/, the folder the AppImage is made from
#          (tools/make_appimage.py). Both show the map in the browser, so pywebview is left out.
# macOS:   dist/BotW Progress Map.app, the map in its own window.
# Build on the oldest system you want to support: on Linux the app needs that system's glibc or newer.
import platform
import re
import sys
from pathlib import Path

from PyInstaller.utils.hooks import collect_all

ROOT = Path(SPECPATH)  # SPECPATH, Analysis, PYZ, EXE, COLLECT and BUNDLE are given by PyInstaller
PACKAGE = ROOT / 'src' / 'botw_progress'
VERSION = re.search(r"^VERSION = '([^']*)'$", (PACKAGE / 'paths.py').read_text(), re.M)[1]
WINDOWS = sys.platform == 'win32'
MACOS = sys.platform == 'darwin'
LINUX = not (WINDOWS or MACOS)
ARCH = {'amd64': 'x86_64', 'arm64': 'aarch64'}.get(platform.machine().lower(), platform.machine().lower())

datas = [(str(PACKAGE / 'web'), 'web')]
binaries = []
hiddenimports = ['texture2ddecoder', 'PIL.WebPImagePlugin', 'PIL.PngImagePlugin', 'segno', 'certifi']
excludes = []
if LINUX:
    excludes.append('webview')
else:
    webview_datas, webview_binaries, webview_imports = collect_all('webview')
    datas += webview_datas
    binaries += webview_binaries
    hiddenimports += ['webview', *webview_imports]

a = Analysis(
    [str(PACKAGE / '__main__.py')],
    pathex=[str(ROOT / 'src')],
    datas=datas,
    binaries=binaries,
    hiddenimports=hiddenimports,
    excludes=excludes,
)
pyz = PYZ(a.pure)

if WINDOWS:
    EXE(
        pyz,
        a.scripts,
        a.binaries,
        a.datas,
        name='BotWProgressMap',
        icon=str(ROOT / 'app.ico'),
        console=False,
    )
else:
    # One folder: the AppImage (Linux) and the .app (macOS) are made from it.
    exe = EXE(
        pyz,
        a.scripts,
        exclude_binaries=True,
        name='botw-progress',
        console=LINUX,  # Linux: started from a terminal it prints there; from the desktop it writes app.log
    )
    folder = COLLECT(exe, a.binaries, a.datas, name='BotWProgressMap')

if LINUX:
    # The single file, next to the AppImage.
    EXE(
        pyz,
        a.scripts,
        a.binaries,
        a.datas,
        name=f'BotWProgressMap-linux-{ARCH}',
        console=True,
    )

if MACOS:
    BUNDLE(
        folder,
        name='BotW Progress Map.app',
        icon=str(PACKAGE / 'web' / 'app-icon.png'),  # made into an .icns by PyInstaller (with Pillow)
        bundle_identifier='local.botw-progress-map',
        info_plist={
            'CFBundleShortVersionString': VERSION,
            'CFBundleVersion': VERSION,
            'NSHighResolutionCapable': True,
        },
    )
