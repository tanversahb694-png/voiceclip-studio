# VoiceClip Studio — Product Requirements Document

_As of 2026-12-18_

> Live, shareable version: https://claude.ai/artifact/Lx61hJr5H25vKWJRZx1cYk

## Overview & Problem Statement
VoiceClip Studio turns a plain voiceover into a finished, captioned video with relevant stock footage, automatically.

Creators who narrate content (reels, explainers, faceless channels) spend hours finding b-roll, cutting it to the voice, and adding captions by hand. This tool does that end to end: transcribe the voice, understand it, fetch matching Pixabay clips, burn captions, and export an MP4. It ships as a Windows desktop app and a web app built from one shared engine.

## Goals & Non-Goals
**Goals**
- Produce a watchable, captioned video from a voice file with no manual editing.
- Match footage to the narration automatically and skip every green-screen clip.
- Run fully on the user's machine (desktop .exe) and also as a hosted web link.
- Keep accuracy high with Whisper, and keep setup to a single free API key.

**Non-Goals**
- Not a full timeline editor; it does not replace Premiere or CapCut.
- Does not generate original footage or voices (no AI video/voice synthesis).
- Does not host a media library; footage is fetched from Pixabay on demand.

## Target Users & Personas
- **Faceless-content creator** — makes narrated reels or shorts daily and needs b-roll fast.
- **Student / educator** — turns a script into an explainer without video-editing skills.
- **Marketer** — produces quick social clips from a voice memo on a schedule.

## User Stories
- As a creator, I upload a voiceover and get a captioned vertical video, so I can post a reel in minutes.
- As a user, I choose portrait, landscape, or square, so the output fits each platform.
- As a user, I toggle captions and background music, so the style matches my channel.
- As a privacy-conscious user, I run the .exe locally, so my audio never leaves my PC.

## Functional Requirements
| # | Feature | Requirement |
|---|---------|-------------|
| F1 | Transcription | Whisper converts voice to text with word-level timestamps |
| F2 | Story analysis | Extract per-scene search keywords offline, with no paid AI |
| F3 | Footage fetch | Query the Pixabay video API per scene, with keyword fallbacks |
| F4 | Green-screen filter | Reject chroma / green-screen / overlay clips automatically |
| F5 | Captions | Burn styled, synced captions; position and color configurable |
| F6 | Music | Optional background track with volume control |
| F7 | Output | Export MP4 in portrait, landscape, or square |
| F8 | Config | Pixabay key and settings via config.ini; the key is never committed |

## How It Works
1. **Transcribe** — faster-whisper produces text segments with word timings.
2. **Plan scenes** — split the transcript into short scenes and pick a search query for each.
3. **Fetch footage** — search Pixabay per scene, drop green-screen clips, download the best match.
4. **Assemble** — crop each clip to fill the frame and place it on the voice timeline.
5. **Caption** — render captions with Pillow and overlay them, synced to the speech.
6. **Export** — mix the voice (and optional music) and encode an H.264 MP4.

## Tech Stack & Architecture
| Layer | Technology |
|-------|------------|
| Transcription | faster-whisper (CTranslate2) |
| Keyword extraction | YAKE (offline) |
| Footage | Pixabay Video API |
| Video / audio | MoviePy + FFmpeg |
| Captions | Pillow (no ImageMagick dependency) |
| Desktop UI | CustomTkinter, packaged with PyInstaller |
| Web UI | Streamlit |
| CI / build | GitHub Actions builds the Windows .exe |

A single core package (`src/voiceclip`) is shared by the desktop app and the web app, so behavior stays identical.

## Non-Functional Requirements
- **Privacy** — desktop mode processes audio locally; the API key stays in a git-ignored file.
- **Portability** — captions avoid ImageMagick, so the .exe runs with no extra installs.
- **Performance** — model size is configurable: small for speed, large-v3 for accuracy.
- **Usability** — one screen, sensible defaults, a live progress bar, and clear errors.
- **Reliability** — missing footage falls back to related keywords, then a plain background.

## Success Metrics
- Time from upload to finished video under a few minutes for a 60-second voiceover (desktop, medium model).
- At least 90% of scenes receive relevant, non-green-screen footage.
- Zero manual edits needed to get a postable video.
- Setup completed with one free API key and no code changes.

## Milestones & Deliverables
| Milestone | Deliverable |
|-----------|-------------|
| M1 | Core engine: transcription, scene planning, Pixabay fetch |
| M2 | Assembly: crop, captions, music, MP4 export |
| M3 | Desktop GUI and Windows .exe (built via GitHub Actions) |
| M4 | Streamlit web app and public link |
| M5 | Documentation: README, PRD, slides |

## Risks & Mitigations
- **Pixabay rate limits or no results** — response caching, fallback queries, and a plain-background fallback.
- **Large Whisper model on low RAM** — configurable model size; the web tier defaults to small.
- **Wrong footage for abstract narration** — multiple keyword fallbacks per scene.
- **Cross-platform packaging issues** — CI builds the .exe on a clean Windows runner.

## Future Enhancements
- Word-by-word (karaoke-style) caption highlighting.
- Optional AI keywording for sharper footage matching.
- More stock sources (e.g. Pexels) and transitions between clips.
- Batch mode and saved style presets per channel.
