"""
VoiceClip Studio - web version (Streamlit).

This is the app behind the public "working link". Deploy it on Streamlit
Community Cloud and add your Pixabay key under App settings -> Secrets:

    [pixabay]
    api_key = "YOUR_KEY_HERE"

Note on resources: Streamlit's free tier has ~1 GB RAM, so the default model
here is 'small' (fast + light). On your own PC the desktop app can use 'medium'
or 'large-v3' for best accuracy.
"""
import os
import sys
import tempfile
from pathlib import Path

import streamlit as st

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "src")
if os.path.isdir(SRC) and SRC not in sys.path:
    sys.path.insert(0, SRC)

from voiceclip.config import load_config  # noqa: E402
from voiceclip.pipeline import run_pipeline  # noqa: E402

st.set_page_config(page_title="VoiceClip Studio", page_icon="🎬", layout="centered")

st.title("🎬 VoiceClip Studio")
st.caption("Upload a voiceover → auto b-roll from Pixabay → captioned video.")


def get_api_key() -> str:
    # Streamlit secrets first, then env / config.ini
    try:
        return st.secrets["pixabay"]["api_key"]
    except Exception:
        return os.environ.get("PIXABAY_API_KEY", "")


with st.sidebar:
    st.header("Options")
    orientation = st.selectbox("Orientation", ["portrait", "landscape", "square"], index=0)
    model = st.selectbox(
        "Whisper model",
        ["tiny", "base", "small", "medium", "large-v3"],
        index=2,
        help="Bigger = more accurate but slower / more memory. 'small' is best for the free web tier.",
    )
    clip_seconds = st.slider("Seconds per clip", 2, 6, 4)
    captions_on = st.checkbox("Burn captions", value=True)
    cap_pos = st.selectbox("Caption position", ["bottom", "center", "top"], index=0)
    music_on = st.checkbox("Background music", value=False)
    music_file = None
    music_vol = 0.12
    if music_on:
        music_upload = st.file_uploader("Music file (mp3/wav)", type=["mp3", "wav", "m4a", "ogg"])
        music_vol = st.slider("Music volume", 0.0, 1.0, 0.12, 0.02)
    else:
        music_upload = None

uploaded = st.file_uploader(
    "Voice / video file",
    type=["mp3", "wav", "m4a", "aac", "ogg", "flac", "mp4", "mov", "mkv", "webm"],
)

go = st.button("Generate video", type="primary", use_container_width=True, disabled=uploaded is None)

if go and uploaded is not None:
    api_key = get_api_key()
    if not api_key:
        st.error(
            "No Pixabay API key configured. On Streamlit Cloud add it under "
            "**App settings → Secrets** as `[pixabay]` `api_key = \"...\"`."
        )
        st.stop()

    tmp = Path(tempfile.mkdtemp(prefix="voiceclip_"))
    in_path = tmp / uploaded.name
    in_path.write_bytes(uploaded.getbuffer())

    music_path = ""
    if music_on and music_upload is not None:
        music_path = str(tmp / music_upload.name)
        Path(music_path).write_bytes(music_upload.getbuffer())

    cfg = load_config(pixabay_api_key=api_key)
    cfg.video.orientation = orientation
    cfg.video.clip_seconds = float(clip_seconds)
    cfg.whisper.model = model
    cfg.captions.enabled = captions_on
    cfg.captions.position = cap_pos
    cfg.music.enabled = music_on
    cfg.music.file = music_path
    cfg.music.volume = music_vol

    out_path = str(tmp / (in_path.stem + "_voiceclip.mp4"))
    bar = st.progress(0.0, text="Starting...")

    def cb(frac, msg):
        bar.progress(min(max(frac, 0.0), 1.0), text=f"{int(frac*100)}%  —  {msg}")

    try:
        with st.spinner("Working... transcription + fetching clips + encoding"):
            res = run_pipeline(str(in_path), out_path, cfg, progress=cb)
        bar.progress(1.0, text="Done!")
        st.success(
            f"Done! Scenes: {len(res.scenes)} · clips found: {res.clips_found} · "
            f"missing: {res.clips_missing}"
        )
        st.video(out_path)
        with open(out_path, "rb") as fh:
            st.download_button(
                "⬇️ Download video", fh, file_name=Path(out_path).name,
                mime="video/mp4", use_container_width=True,
            )
        with st.expander("Transcript"):
            st.write(res.transcript.full_text or "(empty)")
    except Exception as e:
        st.error(f"Something went wrong: {e}")
        st.stop()
