# Qwen3-TTS MLX for M4 Mac — Complete File Index

## 📋 What You're Getting

A complete, self-contained setup for running Qwen3-TTS locally on M4 Mac without HuggingFace CLI.

**Total package size:** ~85 KB (files only; models download separately to `~/models/tts/`)

## 📂 Files in This Package

### Setup Scripts (Run First)

| File | Purpose | Command |
|------|---------|---------|
| `check-host.sh` | Verify Mac prerequisites | `bash check-host.sh` |
| `setup.sh` | Create venv + install packages | `bash setup.sh` |
| `requirements.txt` | Python package dependencies | Used by `setup.sh` |

### Model Management

| File | Purpose | Command |
|------|---------|---------|
| `download-model.py` | Download models to `~/models/tts/` | `python3 download-model.py --help` |

### Quick Testing

| File | Purpose | Command |
|------|---------|---------|
| `test-tts.py` | Test with auto-download models | `python3 test-tts.py` |
| `test-tts-local.py` | Test with local models | `python3 test-tts-local.py` |

### Voice Cloning Tools

| File | Purpose | Command |
|------|---------|---------|
| `voice-clone.py` | Clone voice (auto-download) | `python3 voice-clone.py ref.wav "transcript" "text"` |
| `voice-clone-local.py` | Clone voice (local models) | `python3 voice-clone-local.py ref.wav "transcript" "text"` |

### Voice Design Tools

| File | Purpose | Command |
|------|---------|---------|
| `voice-design.py` | Design voice (auto-download) | `python3 voice-design.py "text" "description"` |
| `voice-design-local.py` | Design voice (local models) | `python3 voice-design-local.py "text" "description"` |

### API Server

| File | Purpose | Command |
|------|---------|---------|
| `api-server.py` | OpenAI-compatible REST API | `python3 api-server.py` |

### Documentation

| File | Purpose | Read When |
|------|---------|-----------|
| `SETUP-GUIDE.md` | Complete setup instructions | First, before running anything |
| `QUICKSTART-LOCAL.md` | Fast path for local models | After setup, when ready to use |
| `README.md` | Comprehensive reference | Need detailed information |
| `INDEX.md` | This file | Understanding file structure |

## 🚀 Quick Start Path

### On Your M4 Mac:

```bash
# 1. Copy this folder to your Mac (however you prefer)
# 2. Open Terminal and navigate to the folder:
cd /path/to/host-setup

# 3. Check prerequisites
bash check-host.sh

# 4. Setup environment (5-10 minutes)
bash setup.sh

# 5. Download recommended models (5-20 minutes)
source .venv/bin/activate
python3 download-model.py --download-all

# 6. Test it works
python3 test-tts-local.py

# 7. You're ready! Next: Use any of the scripts below
```

## 💡 Choose Your Path

### Path A: Preset Voices (Easiest)
```bash
source .venv/bin/activate
python3 -m mlx_audio.tts.generate \
    --model ~/models/tts/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit \
    --text "Hello world" \
    --speaker Ryan
```

### Path B: Voice Cloning (Your Voice)
```bash
source .venv/bin/activate
python3 voice-clone-local.py voices/sample.wav "My transcript" "New text"
```

### Path C: Voice Design (Create Voices)
```bash
source .venv/bin/activate
python3 voice-design-local.py "Hello" "Cheerful young voice"
```

## 📊 What Each Script Does

### `check-host.sh`
**Checks for:**
- macOS + Apple Silicon ✓
- Python 3.10+ ✓
- 8GB+ RAM ✓
- Disk space ✓

**Takes:** 1 second

### `setup.sh`
**Creates:**
- Python `.venv/` virtual environment
- Installs mlx-audio and dependencies
- Creates directories: `models/`, `voices/`, `outputs/`

**Takes:** 5-10 minutes (depends on internet)

### `download-model.py`
**Options:**
- `--download-all` — Downloads recommended models
- `Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit` — Specific model
- `--list` — Show all available models

**Downloads to:** `~/models/tts/` (visible, organized, offline)
**Takes:** 5-20 minutes per model

### `test-tts-local.py`
**Does:**
- Loads model from `~/models/tts/`
- Generates sample audio
- Saves to `outputs/test_local_output.wav`

**Takes:** 10-30 seconds (first run), 5-10 seconds (subsequent)

### `voice-clone-local.py`
**Input:**
- Reference audio (WAV, 3-10 seconds)
- Transcript of what's said
- Text to synthesize

**Output:** `outputs/cloned_voice_local.wav`

### `voice-design-local.py`
**Input:**
- Text to generate
- Voice description (natural language)

**Output:** `outputs/designed_voice_local.wav`
**Requires:** 16GB+ RAM

### `api-server.py`
**Starts:**
- REST API server on localhost:8000
- OpenAI-compatible `/v1/audio/speech` endpoint
- Web interface with docs

## 📦 Model Downloads

When you run `download-model.py`, models go to:

```
~/models/tts/
├── Qwen3-TTS-12Hz-0.6B-Base-8bit/
│   ├── config.json
│   ├── quantization.json
│   ├── model files...
├── Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit/
│   ├── config.json
│   ├── quantization.json
│   ├── model files...
└── Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit/
    ├── config.json
    ├── quantization.json
    └── model files...
```

All models are:
- **Visible:** You can see them in Finder
- **Organized:** One folder per model
- **Reusable:** Downloaded once, works offline
- **Transferable:** Copy to another Mac if needed

## ⚡ Performance Expectations

| Operation | Time | Notes |
|-----------|------|-------|
| `bash check-host.sh` | 1 sec | Fast check |
| `bash setup.sh` | 5-10 min | One-time setup |
| First model download | 5-20 min | Depends on model size + internet |
| First inference | 10-30 sec | Model loading overhead |
| Subsequent inference | 5-10 sec | Model cached in RAM |

## 🔧 System Resources

On your M4 Mac with 32GB RAM:

| Metric | During Inference | Notes |
|--------|-----------------|-------|
| RAM used | 2-3 GB | MLX is efficient |
| CPU usage | 30-50% | Single-threaded |
| Temp | 40-50°C | Comfortable, no fans |
| Power | ~10W | Very efficient |

## 🔒 Privacy & Offline

- ✅ All models run locally
- ✅ No cloud uploads
- ✅ Complete offline after initial download
- ✅ No API keys needed
- ✅ No telemetry or tracking

## ❓ Common Questions

### Q: Do I need HuggingFace CLI?
**A:** No! Use `download-model.py` instead. One-time operation.

### Q: Can I use this offline?
**A:** Yes! After models download to `~/models/tts/`, everything works offline.

### Q: Where do models go?
**A:** `~/models/tts/` — Visible in Finder, standard macOS location.

### Q: Can I move models?
**A:** Yes. You can copy `~/models/tts/` to another Mac or update the model path in scripts.

### Q: Which model should I download?
**A:** Start with `--download-all` (recommended pair). Then add others as needed.

### Q: Do I need 16GB RAM?
**A:** For 0.6B models: 8GB+
   For 1.7B models (VoiceDesign): 16GB+ strongly recommended

### Q: How much disk space?
**A:** ~0.5 GB per 0.6B model, ~0.8 GB per 1.7B model. Total: ~2-3 GB for all.

## 📖 Documentation Map

**Just getting started?** → `SETUP-GUIDE.md`
**Ready to use?** → `QUICKSTART-LOCAL.md`
**Need details?** → `README.md`
**Exploring features?** → Run `--help` on any script

## 🎯 Success Criteria

You'll know everything works when:

```bash
# 1. Runs successfully:
bash check-host.sh

# 2. Runs successfully:
bash setup.sh

# 3. Downloads models:
source .venv/bin/activate
python3 download-model.py --download-all

# 4. Generates audio:
python3 test-tts-local.py
# Expected output: outputs/test_local_output.wav exists
```

## 🚨 Troubleshooting

### "Command not found"
```bash
# Make sure you're in the right directory
cd /path/to/host-setup

# And scripts are executable
chmod +x *.sh *.py
```

### "Python3 not found"
```bash
# Install Homebrew first
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Then install Python
brew install python ffmpeg
```

### "Virtual environment not activated"
```bash
# ALWAYS do this before using any Python scripts:
source .venv/bin/activate
```

### Other issues?
- Check `SETUP-GUIDE.md` Troubleshooting section
- Verify all prerequisites with `bash check-host.sh`
- Ensure models are in `~/models/tts/`

## 📞 Support

- **Comprehensive guide:** Check `../koder/research/tts.md` in parent repo
- **mlx-audio issues:** https://github.com/Blaizzy/mlx-audio/issues
- **Qwen3-TTS info:** https://github.com/QwenLM/Qwen3-TTS

---

**Ready to get started?**

1. Copy this folder to your Mac
2. Open Terminal
3. `cd` into this folder
4. Read `SETUP-GUIDE.md`
5. Run `bash check-host.sh`
6. Run `bash setup.sh`
7. Download models with `python3 download-model.py --download-all`
8. Test with `python3 test-tts-local.py`

**Then enjoy state-of-the-art local TTS on your M4! 🎙️**
