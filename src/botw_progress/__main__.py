"""python -m botw_progress, and the script PyInstaller builds the app from (an absolute import: PyInstaller runs this
file as a script, outside the package)."""

from botw_progress.server import run

run()
