# Complete Setup Guide: Qwen3-TTS MLX on M4 Mac

**Goal:** Run Qwen3-TTS locally on your M4 Mac with models stored at `~/models/tts/`

**Constraints met:**
- ✅ No HuggingFace CLI required for regular use
- ✅ Complete offline capability after initial download
- ✅ Models in standard location: `~/models/tts/`
- ✅ No VM—runs directly on host Mac

## Overview

This setup provides **3 approaches** to use Qwen3-TTS:

1. **Quick test** — Download and test immediately
2. **Local models** — Download specific models to `~/models/tts/`, use offline
3. **Command-line tools** — Use CLI directly with mlx-audio

## 👣 Step 1: Prerequisites Check

Run this **on your M4 Mac**:

```bash
cd host-setup
bash check-host.sh
```

This verifies:
- macOS with Apple Silicon ✓
- Python 3.10+ ✓
- RAM: 8GB+ (16GB recommended) ✓
- Disk space for models ✓

## 👣 Step 2: Environment Setup

Create Python virtual environment:

```bash
bash setup.sh
```

This creates `.venv/` and installs mlx-audio. Takes 5-10 minutes.

**What it does:**
- Python 3.10+ venv
- pip upgrade
- mlx-audio installation
- Directory structure: `models/`, `voices/`, `outputs/`

## 👣 Step 3: Download Models

All models go to: **`~/models/tts/`**

### Recommended (Start here)

```bash
source .venv/bin/activate
python3 download-model.py --download-all
```

Downloads 2 models (~1.2 GB):
- `Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit` — 9 voices
- `Qwen3-TTS-12Hz-0.6B-Base-8bit` — Voice cloning

### Custom Download

```bash
source .venv/bin/activate

# Voice cloning
python3 download-model.py Qwen3-TTS-12Hz-0.6B-Base-8bit

# Voice design (16GB+ RAM needed)
python3 download-model.py Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit

# See all options
python3 download-model.py --list
```

All models download to: `~/models/tts/` (visible, organized, offline-ready)

## 👣 Step 4: Test Installation

```bash
source .venv/bin/activate
python3 test-tts-local.py
```

This:
- Loads a local model
- Generates sample audio
- Saves to `outputs/test_local_output.wav`

If successful ✅, you're ready to use!

## Now Use It

### 🎤 Voice Cloning (Your Voice)

```bash
source .venv/bin/activate
python3 voice-clone-local.py voices/sample.wav "My transcript" "New text"
```

**Example:**
```bash
python3 voice-clone-local.py voices/me.wav "Hello world" "Good morning"
```

Place your reference audio in `voices/` folder.

### 🗣️ Preset Voices (9 Built-in)

```bash
source .venv/bin/activate
python3 -m mlx_audio.tts.generate \
    --model ~/models/tts/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit \
    --text "Hello from Ryan!" \
    --speaker Ryan
```

**Speakers:** Vivian, Serena, Uncle_Fu, Dylan, Eric, Ryan, Aiden, Ono_Anna, Sohee

### 🎨 Voice Design (Create Voices)

```bash
source .venv/bin/activate
python3 voice-design-local.py "Hello" "Cheerful young female with high pitch"
```

Needs `Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit` (16GB+ RAM)

## File Reference

| File | Purpose | Run on |
|------|---------|--------|
| `check-host.sh` | Verify prerequisites | Mac terminal |
| `setup.sh` | Create venv, install packages | Mac terminal |
| `download-model.py` | Download models to `~/models/tts/` | Mac terminal |
| `test-tts.py` | Quick test (auto-download) | Mac terminal |
| `test-tts-local.py` | Test with local models | Mac terminal |
| `voice-clone.py` | Voice cloning (auto-download) | Mac terminal |
| `voice-clone-local.py` | Voice cloning (local models) | Mac terminal |
| `voice-design.py` | Voice design (auto-download) | Mac terminal |
| `voice-design-local.py` | Voice design (local models) | Mac terminal |
| `api-server.py` | REST API server | Mac terminal |
| `requirements.txt` | Python dependencies | pip install |

## Models Explained

### 0.6B Base (Voice Cloning)
```
~/models/tts/Qwen3-TTS-12Hz-0.6B-Base-8bit/
├── config.json
├── quantization.json
├── model files...
```
**Use:** Clone your voice from 3-10 second reference
**Size:** ~0.5 GB
**RAM:** 8 GB+

### 0.6B CustomVoice (9 Preset Voices)
```
~/models/tts/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit/
├── config.json
├── quantization.json
├── model files...
```
**Use:** Ryan, Vivian, Serena, and 6 others
**Size:** ~0.5 GB
**RAM:** 8 GB+

### 1.7B VoiceDesign (Create Custom Voices)
```
~/models/tts/Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit/
├── config.json
├── quantization.json
├── model files...
```
**Use:** Design voices from natural language description
**Size:** ~0.8 GB
**RAM:** 16 GB+ (important!)

## Key Advantages of This Setup

✅ **No HF CLI** — Just download and use
✅ **Offline** — Works completely offline after download
✅ **Visible** — Models in `~/models/tts/` that you can manage
✅ **Fast** — Subsequent runs are 5-10 seconds
✅ **Efficient** — MLX uses 2-3 GB RAM (vs 10+ GB for PyTorch)
✅ **Cool** — 40-50°C on fanless M4 Mac
✅ **Transferable** — Copy `~/models/tts/` to another machine

## Workflow Summary

1. **Initial setup** (once):
   ```bash
   bash setup.sh
   python3 download-model.py --download-all
   ```

2. **Regular use** (every session):
   ```bash
   source .venv/bin/activate
   python3 voice-clone-local.py voices/me.wav "transcript" "new text"
   ```

3. **No more steps needed** — Models cached, offline ready

## Troubleshooting

### Models not downloading
```bash
# Check internet connection
# Try again (HF may have temporary issues)
# Or manually place files in ~/models/tts/
```

### "Permission denied" on scripts
```bash
chmod +x *.sh
chmod +x *.py
```

### "Insufficient memory"
```bash
# Close other apps
# Use 0.6B instead of 1.7B
# Or reduce number of concurrent tasks
```

### "Model not found" after download
```bash
# Verify it downloaded
ls ~/models/tts/

# Reinstall if needed
python3 download-model.py Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit
```

## Next: You're Ready!

- **For quick start:** Read `QUICKSTART-LOCAL.md`
- **For details:** See `README.md`
- **For API:** Run `python3 api-server.py`

---

**Questions?**
- Check the comprehensive guide at `../koder/research/tts.md`
- Refer to: https://github.com/Blaizzy/mlx-audio

**Enjoy local TTS on your M4! 🎙️**
