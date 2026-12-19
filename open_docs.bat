@echo off
REM Open the ActiveWallpaper documentation in the default browser
REM This script opens the built Sphinx documentation

cd /d "%~dp0docs"

if not exist "_build\html\index.html" (
    echo.
    echo Building documentation first...
    echo.
    python -m sphinx -b html . _build\html
)

if exist "_build\html\index.html" (
    echo.
    echo Opening documentation in browser...
    echo.
    start "" "_build\html\index.html"
) else (
    echo.
    echo Error: Documentation not found!
    echo Please ensure Sphinx is installed: pip install sphinx sphinx-rtd-theme myst-parser furo
    echo.
    pause
)
