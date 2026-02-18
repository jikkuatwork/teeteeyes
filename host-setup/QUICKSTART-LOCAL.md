# Quick Start: Local Model Files (No HF CLI, No Internet Required After Setup)

This is the fastest path to get Qwen3-TTS running on your M4 Mac with **complete offline capability**.

## Your Setup: ~/models/tts/<MODEL>

All models download to: **`~/models/tts/`**

After downloading, models work completely **offline** — no internet, no HF CLI, no dependencies on external services.

## Step-by-Step Setup (5 minutes)

### 1. Run on Host Mac First

```bash
bash check-host.sh
```

Confirms Python 3.10+, 8GB+ RAM, and disk space.

### 2. Setup Environment

```bash
bash setup.sh
source .venv/bin/activate
```

Creates Python venv and installs mlx-audio.

### 3. Download Models

Choose based on your use case:

**Option A: Download Recommended Models (Quickest)**
```bash
python3 download-model.py --download-all
```

Downloads two models (~1.2 GB total):
- `Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit` — 9 built-in voices
- `Qwen3-TTS-12Hz-0.6B-Base-8bit` — Voice cloning

Both go to: `~/models/tts/`

**Option B: Download Specific Model**
```bash
# For voice cloning
python3 download-model.py Qwen3-TTS-12Hz-0.6B-Base-8bit

# For voice design (needs 16GB RAM)
python3 download-model.py Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit
```

**Option C: See All Available**
```bash
python3 download-model.py --list
```

### 4. Test It

```bash
source .venv/bin/activate
python3 test-tts-local.py
```

Verifies models load correctly and generates sample audio.

## Now You Can: Use Cases & Commands

### Voice Cloning (Use Your Own Voice)

```bash
source .venv/bin/activate
python3 voice-clone-local.py voices/my_voice.wav "My transcript" "New text to speak"
```

**What you need:**
- `voices/my_voice.wav` — 3-10 second clear audio of yourself
- `"My transcript"` — Exact words spoken in the audio
- `"New text to speak"` — What you want it to say

**Example:**
```bash
python3 voice-clone-local.py voices/greeting.wav "Hello my name is Alex" "Good morning everyone"
```

### Preset Voices (9 Built-in Voices)

```bash
source .venv/bin/activate
python3 -m mlx_audio.tts.generate \
    --model ~/models/tts/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit \
    --text "Hello from Ryan!" \
    --speaker Ryan \
    --output_path outputs/ryan.wav
```

**Speakers:** Vivian, Serena, Uncle_Fu, Dylan, Eric, Ryan, Aiden, Ono_Anna, Sohee

### Voice Design (Create Custom Voices)

```bash
source .venv/bin/activate
python3 voice-design-local.py "Hello" "A cheerful young female voice with high pitch"
```

**Requirements:** 16GB+ RAM and the 1.7B model downloaded

## Model Reference

| Model | Size | Location | Best For |
|-------|------|----------|----------|
| `Qwen3-TTS-12Hz-0.6B-Base-8bit` | ~0.5 GB | `~/models/tts/` | Voice cloning |
| `Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit` | ~0.5 GB | `~/models/tts/` | 9 preset voices |
| `Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit` | ~0.8 GB | `~/models/tts/` | Design custom voices |

## Key Points

✅ **Once downloaded:** Completely offline, no internet needed
✅ **No HuggingFace CLI:** Just download and use
✅ **Models stored locally:** At `~/models/tts/` where you can see them
✅ **Reusable:** Models stay cached, fast subsequent runs
✅ **Transferable:** Copy `~/models/tts/` to another Mac if needed

## Directory Structure After Setup

```
~/
├── models/tts/
│   ├── Qwen3-TTS-12Hz-0.6B-Base-8bit/        [config.json, model, etc.]
│   ├── Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit/ [config.json, model, etc.]
│   └── Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit/ [config.json, model, etc.]
```

## Troubleshooting

### "Model directory not found"
```bash
# Check what's downloaded
ls ~/models/tts/

# Download it
python3 download-model.py Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit
```

### "Insufficient memory"
```bash
# Close other apps and try again
# Or use 0.6B model instead of 1.7B
```

### "Import error: No module named mlx_audio"
```bash
# Activate virtual environment
source .venv/bin/activate

# Reinstall if needed
pip install -U mlx-audio
```

## Advanced: Load Model with Python Code

```python
from mlx_audio.tts.utils import load_model
from mlx_audio.audio_io import write as audio_write
from pathlib import Path

# Point to local model
model_path = Path.home() / "models" / "tts" / "Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit"
model = load_model(str(model_path))

# Generate speech
results = list(model.generate_custom_voice(
    text="Hello from Python!",
    speaker="Ryan",
    language="English",
))

# Save
audio_write("output.wav", results[0].audio, 24000)
```

## What's Next?

- **Voice cloning:** Place audio in `voices/` folder, run `voice-clone-local.py`
- **Batch processing:** Write a Python script to generate multiple audio files
- **Web integration:** Run `python3 api-server.py` for OpenAI-compatible API
- **Different languages:** All models support 10 languages

## Performance on M4

- **First run:** 10-30 seconds (model load + inference)
- **Subsequent runs:** 5-10 seconds
- **Memory:** 2-3 GB (MLX is very efficient!)
- **Temperature:** 40-50°C (comfortable, no fans)

---

**You're all set! Models work offline, no internet needed, no HF CLI. Enjoy! 🎙️**
