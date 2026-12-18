"""
Entry point for the desktop app (this is what PyInstaller turns into the .exe).

Run locally with:   python run_gui.py
"""
import os
import sys

# Make `import voiceclip` work both from source and from the frozen .exe.
BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "src")
if os.path.isdir(SRC) and SRC not in sys.path:
    sys.path.insert(0, SRC)

from voiceclip.gui import main

if __name__ == "__main__":
    main()
