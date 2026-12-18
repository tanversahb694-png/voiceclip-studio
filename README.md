# 🎬 VoiceClip Studio

Turn a **voiceover** into a finished **captioned video with automatic b-roll**.

You give it a voice recording. It:

1. **Transcribes** the audio with **Whisper** (accurate, word-level timing).
2. **Understands the story** and breaks it into scenes (offline keyword extraction — no paid AI needed).
3. **Fetches matching footage** for each scene from the **Pixabay video API**.
4. **Skips all green-screen / chroma-key clips** automatically.
5. **Burns clean captions** synced to the speech.
6. Adds **optional background music** (your own files / themes, with volume control).
7. **Exports an MP4** — portrait, landscape, or square.

It ships in **two forms from the same engine**:

- 🖥️ **Desktop app** → packaged as a **Windows `.exe`**
- 🌐 **Web app** (Streamlit) → for the public **live link**

---

## 📁 Project structure

```
voiceclip-studio/
├── run_gui.py              # desktop app entry (this becomes the .exe)
├── app_streamlit.py        # web app (Streamlit Cloud live link)
├── cli.py                  # optional command-line runner
├── config.example.ini      # copy to config.ini and add your key
├── requirements.txt        # core dependencies
├── packages.txt            # system package for Streamlit Cloud (ffmpeg)
├── voiceclip.spec          # PyInstaller build recipe
├── build.bat               # one-click local Windows build
├── .github/workflows/
│   └── build-exe.yml        # auto-builds the .exe on GitHub
├── assets/
│   ├── music/              # drop royalty-free music here (optional)
│   └── fonts/              # drop a bold .ttf for nicer captions (optional)
└── src/voiceclip/
    ├── config.py           # settings + key loading
    ├── transcribe.py       # Whisper (faster-whisper)
    ├── analyze.py          # story → scenes → search queries (YAKE)
    ├── pixabay.py          # search + green-screen filter + download
    ├── assemble.py         # MoviePy + Pillow captions + music → MP4
    ├── pipeline.py         # ties everything together
    └── gui.py              # CustomTkinter desktop UI
```

---

## 🔑 Step 1 — Get your free Pixabay API key (1 minute)

1. Go to **https://pixabay.com/** and log in (free account).
2. Open **https://pixabay.com/api/docs/**.
3. Your key is shown near the top under **“Your API key”**. Copy it.

Then **copy `config.example.ini` → `config.ini`** and paste the key:

```ini
[pixabay]
api_key = your_real_key_here
```

> `config.ini` is git-ignored, so your key never gets uploaded to GitHub.

---

## 🖥️ Step 2 — Run the desktop app (from source)

Requires **Python 3.11 (64-bit)**.

```bash
pip install -r requirements.txt
python run_gui.py
```

Pick a voice file, choose your options, hit **Generate video**. The output MP4 is
saved next to your input file as `<name>_voiceclip.mp4`.

> First run downloads the Whisper model once (then it's offline). `medium` is a
> great balance; use `large-v3` for maximum accuracy, `small` for speed.

---

## 🌐 Step 3 — The live web link (Streamlit)

**Run locally:**
```bash
pip install -r requirements-web.txt
streamlit run app_streamlit.py
```

**Deploy the public link (Streamlit Community Cloud):**
1. Push this repo to GitHub (Step 5).
2. Go to **https://share.streamlit.io** → **New app** → pick your repo.
3. Set **Main file path** to `app_streamlit.py`.
4. Open **Advanced settings → Secrets** and paste:
   ```toml
   [pixabay]
   api_key = "your_real_key_here"
   ```
5. Click **Deploy**. The URL it gives you is your **Application Working Link**. ✅

> The free tier has ~1 GB RAM, so keep the model on **`small`** there. Your
> desktop `.exe` can use bigger models.

---

## 📦 Step 4 — Get the Windows `.exe`

### Option A (recommended): let GitHub build it for you
You don't need to compile anything.

1. Push the repo to GitHub (Step 5).
2. GitHub Actions runs `build-exe.yml` automatically.
3. Open the **Actions** tab → latest run → **Artifacts** → download
   **`VoiceClipStudio-windows`** → inside is `VoiceClipStudio.exe`.
4. (Optional) Push a tag to also publish a Release:
   ```bash
   git tag v1.0.0
   git push origin v1.0.0
   ```
   The `.exe` is then attached under **Releases**.

### Option B: build it on your own Windows PC
Double-click **`build.bat`** (needs Python 3.11). When it finishes, the app is at
`dist\VoiceClipStudio.exe`.

> **Keep `config.ini` in the same folder as the `.exe`** (with your Pixabay key),
> or paste the key inside the app on first launch.

---

## 🐙 Step 5 — Push to GitHub (your Code link)

```bash
cd voiceclip-studio
git init
git add .
git commit -m "VoiceClip Studio"
git branch -M main
git remote add origin https://github.com/<your-username>/voiceclip-studio.git
git push -u origin main
```

The repo URL is your **Code Deployment Link**. ✅
(`config.ini`, `.env`, and secrets are ignored, so your key stays private.)

---

## ✅ The 4 submission links — where each one comes from

| # | Form field | What to submit |
|---|------------|----------------|
| 1 | **Code Deployment Link** | your GitHub repo URL (Step 5) |
| 2 | **PRD Document Link** | the PRD doc (shared separately) |
| 3 | **Application working Link** | your Streamlit app URL (Step 3) |
| 4 | **Slides Link** | upload the provided PPTX/PDF to Drive/Canva and share the link |

---

## ⚙️ Config reference (`config.ini`)

| Section | Key | Meaning |
|--------|-----|---------|
| `pixabay` | `api_key` | your Pixabay key |
| `whisper` | `model` | `tiny`/`base`/`small`/`medium`/`large-v3` |
| `whisper` | `language` | `auto` or a code like `en`, `ur`, `hi` |
| `video` | `orientation` | `portrait` / `landscape` / `square` |
| `video` | `clip_seconds` | how often the b-roll switches |
| `captions` | `enabled`, `position`, `color`, `outline`, `font_scale` | caption style |
| `music` | `enabled`, `file`, `theme`, `volume` | background music |

---

## 🛠️ Troubleshooting

- **“No Pixabay API key found”** → add it to `config.ini` or paste it in the app.
- **Captions look plain** → drop a bold font (e.g. `Montserrat-Bold.ttf`) into `assets/fonts/`.
- **First run is slow** → it's downloading the Whisper model once; later runs are fast.
- **Streamlit runs out of memory** → use the `small` model there.
- **A scene had no footage** → it falls back to related keywords, then a plain
  background; try more descriptive narration or a smaller `clip_seconds`.

---

Made with Whisper · Pixabay · MoviePy · CustomTkinter · Streamlit.
