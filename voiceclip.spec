# -*- mode: python ; coding: utf-8 -*-
#
# PyInstaller spec for VoiceClip Studio (one-file Windows .exe).
# Build with:   pyinstaller voiceclip.spec
#
from PyInstaller.utils.hooks import collect_all, collect_submodules

datas, binaries, hiddenimports = [], [], []

# Packages that ship data files / native libraries we must bundle.
for pkg in ("customtkinter", "faster_whisper", "ctranslate2", "imageio_ffmpeg", "yake"):
    try:
        d, b, h = collect_all(pkg)
        datas += d
        binaries += b
        hiddenimports += h
    except Exception:
        pass

# MoviePy + its runtime deps are imported dynamically.
hiddenimports += collect_submodules("moviepy")
hiddenimports += [
    "imageio", "imageio_ffmpeg", "proglog", "decorator", "tqdm",
    "PIL", "PIL.Image", "PIL.ImageDraw", "PIL.ImageFont",
    "numpy", "requests", "dotenv",
    # yake's dependency tree
    "segtok", "segtok.segmenter", "segtok.tokenizer",
    "jellyfish", "networkx", "tabulate", "click",
]

# Bundle the project's assets (music/fonts) next to the exe's data.
if __import__("os").path.isdir("assets"): datas += [("assets", "assets")]

block_cipher = None

a = Analysis(
    ["run_gui.py"],
    pathex=["src"],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    runtime_hooks=[],
    excludes=["streamlit", "tkinter.test", "test"],
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name="VoiceClipStudio",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,          # windowed app (no console)
    icon="assets/icon.ico" if __import__("os").path.exists("assets/icon.ico") else None,
)
