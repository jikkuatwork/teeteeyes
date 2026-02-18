# Qwen3-TTS MLX Setup for Mac M4

Run state-of-the-art text-to-speech locally on your M4 Mac with **NO HuggingFace CLI required**. Models download automatically on first use.

## Quick Start

### 1. Check Prerequisites (Run on Host Mac)

```bash
bash check-host.sh
```

This verifies:
- macOS with Apple Silicon
- Python 3.10+
- Sufficient RAM (8GB min, 16GB recommended)
- Disk space

### 2. Run Setup (Copy folder to Mac first)

```bash
bash setup.sh
```

This:
- Creates a Python virtual environment
- Installs mlx-audio and dependencies
- Creates necessary directories
- Takes ~5-10 minutes

### 3. Test Installation

```bash
source .venv/bin/activate
python3 test-tts.py
```

First run downloads the model (~0.5 GB), subsequent runs are much faster.

## What You Can Do

### Voice Cloning (Replicate your voice)

```bash
source .venv/bin/activate
python3 voice-clone.py voices/my_voice.wav "This is what I sound like" "New text to speak"
```

**Requirements:**
- Reference audio: 3-10 second WAV file of clear speech
- Transcript: Exact words spoken in the reference
- Audio quality: The better the quality, the better the clone

### Voice Design (Create a voice from description)

```bash
source .venv/bin/activate
python3 voice-design.py "Hello world" "A cheerful young female voice with high pitch"
```

**Description ideas:**
- Age/gender: "young female", "elderly male"
- Tone: "warm", "energetic", "calm", "professional"
- Style: "with an accent", "speaking slowly", "slightly husky"

### Preset Voices (9 built-in voices)

```bash
source .venv/bin/activate
python3 -m mlx_audio.tts.generate \
    --model mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit \
    --text "Hello from Ryan!" \
    --speaker Ryan \
    --output_path outputs/ryan.wav
```

**Available speakers:** Vivian, Serena, Uncle_Fu, Dylan, Eric, Ryan, Aiden, Ono_Anna, Sohee

## Directory Structure

After setup, you'll have:

```
qwen3-tts/
├── .venv/              # Python virtual environment (created by setup.sh)
├── models/             # Downloaded models cache
├── voices/             # Place reference audio here for cloning
├── outputs/            # Generated audio files
├── test-tts.py         # Quick test script
├── voice-clone.py      # Voice cloning example
├── voice-design.py     # Voice design example
├── requirements.txt    # Dependencies
└── setup.sh            # Setup script
```

## Models Available

| Model | Size | Use Case | Memory |
|-------|------|----------|--------|
| `0.6B-Base` | ~0.5 GB | Voice cloning | 8 GB RAM |
| `0.6B-CustomVoice` | ~0.5 GB | 9 preset voices | 8 GB RAM |
| `1.7B-VoiceDesign` | ~0.8 GB | Design custom voices | **16 GB RAM** |

Models download automatically on first use (no manual download needed).

## Command-Line Usage

After activating your venv, you can use mlx-audio directly:

```bash
# Basic usage
python -m mlx_audio.tts.generate \
    --model mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit \
    --text "Hello world!" \
    --output_path outputs/hello.wav

# With a specific speaker
python -m mlx_audio.tts.generate \
    --model mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit \
    --text "Good morning!" \
    --speaker Ryan \
    --output_path outputs/ryan.wav

# Voice cloning
python -m mlx_audio.tts.generate \
    --model mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit \
    --text "I'm speaking with my cloned voice" \
    --ref_audio voices/me.wav \
    --ref_text "This is my voice" \
    --output_path outputs/cloned.wav

# See all options
python -m mlx_audio.tts.generate --help
```

## Performance Expectations

### First Run
- Model download: 1-5 minutes (depends on internet)
- First inference: 10-30 seconds (model loading + inference)

### Subsequent Runs
- ~5-10 seconds per generation (including model loading)
- Use **WAV output** for fastest results (no re-encoding)

### System Resources (M4 with unified memory)
- RAM: 2-3 GB during inference
- CPU usage: 30-50%
- Temperature: 40-50°C (comfortable, no fans)

## Troubleshooting

### ModuleNotFoundError: No module named 'mlx_audio'

**Solution:** Activate the virtual environment first
```bash
source .venv/bin/activate
```

### Model download fails or is slow

**Solution:** Models are cached after first download. If download fails:
- Check internet connection
- Try again (may be temporary HF issue)
- Models are stored in `~/.cache/huggingface/hub/`

### "Insufficient memory" error

**Solution:**
- Close other applications
- Use 0.6B model instead of 1.7B
- Use more aggressive quantization (4-bit instead of 8-bit)

### Audio output is silent or garbled

**Solution:**
- Ensure reference audio is clear WAV format
- Check that transcript matches exactly what's spoken
- Verify sample rate is 24000 Hz

### Mac gets hot / fans spin up

**Solution:**
- Confirm you're using MLX models (not PyTorch)
- Close memory-intensive apps
- MLX should use 2-3GB, not 10+ GB

## Advanced Usage: Python API

```python
from mlx_audio.tts.utils import load_model
from mlx_audio.audio_io import write as audio_write

# Load model once
model = load_model("mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit")

# Generate multiple outputs efficiently
for text in ["Hello", "Welcome", "Goodbye"]:
    results = list(model.generate_custom_voice(
        text=text,
        speaker="Ryan",
        language="English",
    ))
    audio = results[0].audio
    audio_write(f"output_{text.lower()}.wav", audio, 24000)
```

## Language Support

All models support 10 languages:
- Chinese (Simplified & Traditional)
- English
- Japanese
- Korean
- German
- French
- Russian
- Portuguese
- Spanish
- Italian

## Tips for Best Results

1. **Voice Cloning:**
   - Use 5-10 second clips of clear speech
   - Quiet background (no music/noise)
   - Consistent emotional tone
   - Natural speaking pace

2. **Voice Design:**
   - Be specific in descriptions
   - Combine traits: "young, energetic, female, speaking quickly"
   - Test variations to find the sound you want

3. **General:**
   - WAV output is faster (no encoding)
   - Convert MP3 afterward if needed: `ffmpeg -i file.wav file.mp3`
   - Keep reference audio files in `voices/` for easy access

## What NOT to do

- ❌ Don't use PyTorch models (use MLX only)
- ❌ Don't close the terminal while generating (waits for process)
- ❌ Don't delete `~/.cache/huggingface/hub/` (loses downloaded models)

## Further Reading

- **Qwen3-TTS Documentation:** https://github.com/QwenLM/Qwen3-TTS
- **mlx-audio GitHub:** https://github.com/Blaizzy/mlx-audio
- **MLX Framework:** https://github.com/ml-explore/mlx

## Support

- Check the guide at: `../koder/research/tts.md`
- Common issues: See Troubleshooting section above
- Report issues: https://github.com/Blaizzy/mlx-audio/issues

---

**Enjoy state-of-the-art local TTS on your M4 Mac! 🎙️**
