@echo off
REM ============================================================
REM  Build VoiceClipStudio.exe locally on Windows.
REM  Requires: Python 3.11 (64-bit) installed and on PATH.
REM  Just double-click this file, or run it in a terminal.
REM ============================================================
setlocal

echo [1/4] Creating virtual environment...
python -m venv .venv || goto :err
call .venv\Scripts\activate.bat

echo [2/4] Installing dependencies (this can take a few minutes)...
python -m pip install --upgrade pip
pip install -r requirements.txt || goto :err
pip install pyinstaller==6.10.0 || goto :err

echo [3/4] Building the .exe with PyInstaller...
pyinstaller voiceclip.spec --noconfirm || goto :err

echo [4/4] Done!
echo.
echo Your app is here:  dist\VoiceClipStudio.exe
echo Remember to keep config.ini next to the .exe (with your Pixabay key).
echo.
pause
exit /b 0

:err
echo.
echo BUILD FAILED. Scroll up to see the error.
pause
exit /b 1
