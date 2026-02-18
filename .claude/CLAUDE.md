# Qwen3-TTS MLX Project Context

## Project Overview

**Goal:** Enable running Qwen3-TTS (state-of-the-art text-to-speech) locally on M4 Mac with voice cloning, preset voices, and voice design capabilities.

**Status:** ✅ Core setup complete, ready for host deployment

**Key Constraint:** NO HuggingFace CLI required — models download to `~/models/tts/` and work offline.

---

## What This Project Contains

### 1. Research & Documentation
- **`koder/research/tts.md`** — Comprehensive TTS guide covering:
  - Qwen3-TTS background and capabilities
  - MLX framework advantages
  - Model selection and downloading
  - Python API and CLI usage
  - Performance optimization
  - Troubleshooting guide
  - References and resources

### 2. Host Setup Package
- **`host-setup/`** — Complete ready-to-use setup for M4 Mac:
  - Setup scripts: `check-host.sh`, `setup.sh`
  - Model downloader: `download-model.py` (no HF CLI!)
  - Testing tools: `test-tts-local.py`, `test-tts.py`
  - Voice tools: `voice-clone-local.py`, `voice-design-local.py`
  - API server: `api-server.py`
  - Comprehensive docs (see below)

### 3. Documentation Stack
- **`START-HERE.txt`** — Quick 2-minute checklist (read first!)
- **`SETUP-GUIDE.md`** — Step-by-step setup instructions
- **`QUICKSTART-LOCAL.md`** — Fast reference after setup
- **`README.md`** — Comprehensive feature guide
- **`INDEX.md`** — Complete file inventory and descriptions
- **`requirements.txt`** — Python dependencies

### 4. State Tracking
- **`koder/STATE.md`** — Living document tracking:
  - What has happened
  - Current state
  - What comes next

### 5. Setup Summary
- **`SETUP-SUMMARY.md`** — High-level project overview

---

## Quick Reference: File Locations

```
/home/kodeman/Projects/tts/
├── .claude/CLAUDE.md                    ← You are here
├── host-setup/                          ← COPY THIS TO M4 MAC
│   ├── check-host.sh                    # Verify prerequisites
│   ├── setup.sh                         # Create venv + install
│   ├── download-model.py                # Download models (no HF CLI!)
│   ├── test-tts-local.py                # Test with local models
│   ├── voice-clone-local.py             # Voice cloning
│   ├── voice-design-local.py            # Voice design
│   ├── api-server.py                    # REST API
│   ├── START-HERE.txt                   # Read first!
│   ├── SETUP-GUIDE.md                   # Detailed setup
│   ├── QUICKSTART-LOCAL.md              # Quick ref
│   ├── README.md                        # Comprehensive
│   ├── INDEX.md                         # File guide
│   └── requirements.txt                 # Dependencies
├── koder/
│   ├── research/tts.md                  # Original TTS guide
│   └── STATE.md                         # Living state tracker
├── SETUP-SUMMARY.md                     # Project overview
└── .git/                                # Git repository
```

---

## Model Information

### Recommended Models (Start here)
```bash
# Download with:
python3 download-model.py --download-all

# Gets:
├── Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit   (~0.5 GB) - 9 preset voices
└── Qwen3-TTS-12Hz-0.6B-Base-8bit          (~0.5 GB) - Voice cloning
```

### Optional Models
```bash
# Voice design (needs 16GB+ RAM)
python3 download-model.py Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit   (~0.8 GB)

# See all
python3 download-model.py --list
```

### Where Models Go
```
~/models/tts/
├── Qwen3-TTS-12Hz-0.6B-Base-8bit/
├── Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit/
└── Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit/  (optional)
```

All models are:
- ✅ **Offline** — Work completely offline after download
- ✅ **Visible** — Can see in Finder at `~/models/tts/`
- ✅ **Reusable** — Downloaded once, used many times
- ✅ **Transferable** — Copy to another Mac if needed

---

## How to Use This Project

### Scenario 1: "Help me deploy to M4 Mac"
1. Check `host-setup/START-HERE.txt` for quick checklist
2. Follow steps in `host-setup/SETUP-GUIDE.md`
3. Key files: `setup.sh`, `download-model.py`, `test-tts-local.py`

### Scenario 2: "How do I use voice cloning?"
1. Place audio in `voices/sample.wav`
2. Run: `python3 voice-clone-local.py voices/sample.wav "transcript" "new text"`
3. Output in `outputs/cloned_voice_local.wav`
4. Details: `host-setup/QUICKSTART-LOCAL.md`

### Scenario 3: "I need to design a custom voice"
1. Ensure 16GB+ RAM available
2. Run: `python3 voice-design-local.py "text" "voice description"`
3. Output in `outputs/designed_voice_local.wav`
4. Examples: `host-setup/README.md`

### Scenario 4: "I want to use the REST API"
1. Run: `python3 api-server.py`
2. Server starts on `http://localhost:8000`
3. See `host-setup/api-server.py` for endpoint details

### Scenario 5: "Models won't download / something's broken"
1. Verify setup: `bash check-host.sh`
2. Check docs: `host-setup/README.md` Troubleshooting section
3. Verify models: `ls ~/models/tts/`

---

## Key Technical Details

### No HuggingFace CLI
- **Why:** Simpler setup, fewer dependencies
- **How:** Custom `download-model.py` script handles downloads
- **Where:** Models go to `~/models/tts/`
- **Benefit:** Clean, organized, offline-ready

### MLX Optimization
- **What:** Apple's optimized ML framework for Apple Silicon
- **Why:** Uses unified memory architecture (CPU/GPU share memory)
- **Result:**
  - 2-3 GB RAM usage (vs 10+ GB for PyTorch)
  - 40-50°C temperature (comfortable, no fans)
  - 5-10 seconds per generation
- **Reference:** `koder/research/tts.md` Section 2.2

### Local Models
- **Download location:** `~/models/tts/`
- **After download:** Works 100% offline
- **Management:** Easy to see, backup, or transfer
- **Caching:** Downloaded once, cached for reuse

---

## System Requirements (Your M4 Mac)

| Component | Your Setup | Required |
|-----------|-----------|----------|
| **CPU** | M4 | Apple Silicon ✓ |
| **RAM** | 32GB | 8GB min, 16GB recommended ✓ |
| **OS** | macOS | Sequoia or later ✓ |
| **Python** | 3.x (install) | 3.10+ |
| **Disk** | Plenty | 2-5 GB for models ✓ |

---

## Common Commands Reference

### Setup (One-time)
```bash
# Navigate to folder
cd host-setup

# Check prerequisites
bash check-host.sh

# Create environment
bash setup.sh

# Download models
source .venv/bin/activate
python3 download-model.py --download-all

# Test it works
python3 test-tts-local.py
```

### Usage (Every session)
```bash
# Activate environment
source .venv/bin/activate

# Voice cloning
python3 voice-clone-local.py voices/sample.wav "transcript" "text"

# Preset voices
python3 -m mlx_audio.tts.generate \
    --model ~/models/tts/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit \
    --text "Hello!" \
    --speaker Ryan

# Voice design (16GB+ RAM)
python3 voice-design-local.py "Hello" "Cheerful young voice"

# API server
python3 api-server.py
```

---

## Preset Voices Available

The 9 built-in voices (for CustomVoice models):

| Voice | Type | Language |
|-------|------|----------|
| **Vivian** | Young female | Chinese |
| **Serena** | Warm female | Chinese |
| **Uncle_Fu** | Seasoned male | Chinese |
| **Dylan** | Young male | Chinese (Beijing) |
| **Eric** | Lively male | Chinese (Sichuan) |
| **Ryan** | Dynamic male | English |
| **Aiden** | Clear male | English |
| **Ono_Anna** | Playful female | Japanese |
| **Sohee** | Warm female | Korean |

All support 10 languages: Chinese, English, Japanese, Korean, German, French, Russian, Portuguese, Spanish, Italian.

---

## Project Structure Summary

```
Qwen3-TTS MLX Project (~/Projects/tts)
│
├── RESEARCH PHASE (Completed)
│   └── koder/research/tts.md — Comprehensive TTS guide
│
├── SETUP PHASE (Completed)
│   └── host-setup/ — Production-ready M4 setup
│       ├── Scripts (executable)
│       ├── Documentation (guides)
│       └── Tests (verification)
│
├── DEPLOYMENT PHASE (Ready)
│   └── Copy host-setup/ to M4 Mac → Run setup.sh
│
└── USAGE PHASE (After deployment)
    ├── Voice cloning
    ├── Preset voices
    ├── Voice design
    └── API integration
```

---

## Git Status

- **Current branch:** main
- **Latest commit:** "Add complete Qwen3-TTS MLX setup for M4 Mac host"
- **Status:** All files committed and ready

---

## How Claude Code Can Help

When you open Claude Code on this project and ask for help:

### ✅ It knows about:
- Complete project structure and all files
- Research background and technical details
- Setup requirements and procedures
- Model information and locations
- Common use cases and commands
- Troubleshooting approaches

### ✅ It can help with:
- **Deployment:** "Help me copy this to my Mac and set it up"
- **Usage:** "How do I clone my voice?"
- **Integration:** "Can I use this as an API?"
- **Troubleshooting:** "Something's not working"
- **Enhancement:** "Can we add feature X?"
- **Documentation:** "Update the guide with..."
- **State tracking:** Check `koder/STATE.md` for progress

### ✅ It remembers:
- Project goals and constraints
- What's been completed (all setup files)
- Technical decisions (MLX, local models, no HF CLI)
- File locations and purposes
- Common workflows and commands

---

## Next Actions

See `koder/STATE.md` for:
- ✅ What has been completed
- 📊 Current state
- 🚀 What comes next

---

## Quick Links

- **Start setup on M4:** `host-setup/START-HERE.txt`
- **Detailed setup:** `host-setup/SETUP-GUIDE.md`
- **Quick reference:** `host-setup/QUICKSTART-LOCAL.md`
- **Full docs:** `host-setup/README.md`
- **Original guide:** `koder/research/tts.md`
- **Progress tracking:** `koder/STATE.md`

---

**Last Updated:** February 18, 2026
**Maintained by:** Claude Code
**Status:** ✅ Ready for M4 Mac deployment
