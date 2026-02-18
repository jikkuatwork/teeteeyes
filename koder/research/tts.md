# Running Qwen3-TTS with MLX on Your Mac M4: A Comprehensive Guide

**Author:** Manus AI
**Date:** February 17, 2026

---

## 1. Introduction

On January 22, 2026, Alibaba's Qwen team open-sourced the **Qwen3-TTS** family, a state-of-the-art series of text-to-speech models that support voice cloning, voice design, and high-quality multilingual speech generation across 10 languages [1]. Within days of the release, the community ported the models to Apple's **MLX** framework via the **mlx-audio** library, enabling Mac users with Apple Silicon chips to run these models locally with dramatically improved efficiency [2] [3].

This guide walks you through every step required to get Qwen3-TTS running on a **Mac M4** using the MLX-optimized models. It covers prerequisites, environment setup, model selection and download, usage via both the command line and Python API, and performance tuning. Whether you want to clone a voice from a 3-second audio clip, generate speech with one of nine built-in voices, or design an entirely new voice from a text description, this guide has you covered.

---

## 2. Background

### 2.1. What Is Qwen3-TTS?

Qwen3-TTS is a series of powerful speech generation models developed by the Qwen team at Alibaba Cloud. Powered by the innovative **Qwen3-TTS-Tokenizer-12Hz** multi-codebook speech encoder, the system achieves efficient compression and robust representation of speech signals. It uses a **Dual-Track** hybrid streaming architecture that can deliver the first audio packet after processing just a single character, with end-to-end synthesis latency as low as 97 ms [1].

The model family ships in two sizes — **0.6B** and **1.7B** parameters — and three functional variants:

| Variant | Functionality | Key Capability |
|---|---|---|
| **Base** | 3-second voice cloning from a reference audio clip and its transcript. | Replicating any speaker's voice. |
| **CustomVoice** | Speech generation using 9 premium built-in voices, with optional style and emotion instructions. | Expressive, controllable TTS with preset speakers. |
| **VoiceDesign** | Creates an entirely new voice identity from a free-form natural-language description. | Designing custom voices without any audio reference. |

All variants support 10 languages: Chinese, English, Japanese, Korean, German, French, Russian, Portuguese, Spanish, and Italian [1].

### 2.2. What Is MLX and Why Does It Matter?

**MLX** is Apple's open-source array framework designed specifically for machine learning research and inference on Apple Silicon [4]. Unlike PyTorch, which was originally designed for NVIDIA GPUs, MLX is optimized for the unified memory architecture of M-series chips, meaning the CPU, GPU, and Neural Engine can share data without costly memory copies.

The practical impact is significant. Community benchmarks on an M4 MacBook Air (fanless) show that running Qwen3-TTS through MLX rather than standard PyTorch reduces RAM usage from over 10 GB to approximately 2–3 GB, and CPU temperature from 80–90 °C down to 40–50 °C [5]. This makes local TTS inference not only feasible but comfortable on a fanless laptop.

### 2.3. What Is mlx-audio?

**mlx-audio** is an open-source Python library built on top of MLX that provides a unified interface for text-to-speech (TTS), speech-to-text (STT), and speech-to-speech (STS) models on Apple Silicon [3]. It includes native support for Qwen3-TTS alongside other models like Kokoro, CSM, and Dia. The library offers a command-line interface, a Python API, an OpenAI-compatible REST API server, and even a web UI with 3D audio visualization.

---

## 3. Prerequisites

Before you begin, ensure you have the following:

| Requirement | Details |
|---|---|
| **Hardware** | Mac with Apple Silicon (M1, M2, M3, or M4). |
| **Operating System** | macOS (Sequoia or later recommended). |
| **RAM** | At least 8 GB for 0.6B models; 16 GB recommended for 1.7B models. |
| **Disk Space** | 1–5 GB per model depending on quantization level. |
| **Python** | Version 3.10 or newer. |
| **Homebrew** | The macOS package manager (for installing Python and ffmpeg). |
| **ffmpeg** | Required for MP3/FLAC output; WAV works without it. |

---

## 4. Environment Setup

### 4.1. Install Homebrew

If Homebrew is not already installed, open the **Terminal** app (found in Applications > Utilities) and run:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Follow the on-screen instructions. After installation, you may need to add Homebrew to your shell path as prompted.

### 4.2. Install Python and FFmpeg

Use Homebrew to install a recent version of Python and the `ffmpeg` multimedia framework:

```bash
brew install python ffmpeg
```

The system Python that ships with macOS is typically older (e.g., 3.9.6 on macOS Tahoe). Using Homebrew's Python ensures compatibility with mlx-audio, which requires Python 3.10 or newer [6].

### 4.3. Create a Virtual Environment

It is strongly recommended to use a Python virtual environment to isolate your dependencies. There are two approaches.

**Option A: Standalone setup (recommended for beginners)**

```bash
mkdir qwen3-tts
cd qwen3-tts
python3 -m venv .venv
source .venv/bin/activate
pip install -U mlx-audio
```

This single `pip install` command pulls in the MLX framework, the mlx-audio library, and all required dependencies [3].

**Option B: Clone the community starter project**

The [kapi2800/qwen3-tts-apple-silicon](https://github.com/kapi2800/qwen3-tts-apple-silicon) repository provides a ready-made project structure with a menu-driven `main.py` script, a `voices/` directory for reference audio, and an `outputs/` directory for generated files [5]:

```bash
git clone https://github.com/kapi2800/qwen3-tts-apple-silicon.git
cd qwen3-tts-apple-silicon
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

## 5. Downloading MLX Models

### 5.1. Available Models

The **mlx-community** organization on Hugging Face hosts pre-converted MLX versions of every Qwen3-TTS model in multiple quantization levels [7]. The following table lists all available models:

| Model | Quantization | Approx. Size | Downloads |
|---|---|---|---|
| `mlx-community/Qwen3-TTS-12Hz-0.6B-Base-4bit` | 4-bit | ~0.4 GB | 1.6k |
| `mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit` | 8-bit | ~0.5 GB | 15.4k |
| `mlx-community/Qwen3-TTS-12Hz-0.6B-Base-bf16` | BF16 (full) | ~0.9 GB | 2.2k |
| `mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-4bit` | 4-bit | ~0.4 GB | 370 |
| `mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit` | 8-bit | ~0.5 GB | 13.8k |
| `mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-bf16` | BF16 (full) | ~0.9 GB | 538 |
| `mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-4bit` | 4-bit | ~0.6 GB | 703 |
| `mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit` | 8-bit | ~0.8 GB | 2.3k |
| `mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-bf16` | BF16 (full) | ~4.5 GB | 2.8k |
| `mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-bf16` | BF16 (full) | ~4.5 GB | 1.3k |

Additional 5-bit and 6-bit variants are also available for most models. The **8-bit** quantized models are the most popular choice in the community, offering an excellent balance between quality and resource usage [7].

### 5.2. How to Download

**Automatic download (easiest):** When you specify a Hugging Face model ID (e.g., `mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit`) in your code or CLI command, mlx-audio will automatically download and cache the model on first use.

**Manual download via Hugging Face CLI:** If you prefer to download models ahead of time, install the Hugging Face CLI and use it:

```bash
pip install -U "huggingface_hub[cli]"
huggingface-cli download mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit --local-dir ./models/Qwen3-TTS-12Hz-0.6B-Base-8bit
```

**Manual download via the web:** Visit the model page on [Hugging Face](https://huggingface.co/collections/mlx-community/qwen3-tts) and click the download button for each file. Place all files into a local directory.

### 5.3. Recommended Models for Mac M4

For a Mac M4 with 16 GB of unified memory, the following combination is recommended as a starting point:

| Use Case | Recommended Model |
|---|---|
| Voice Cloning | `mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit` |
| Preset Voices + Emotion | `mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit` |
| Custom Voice from Description | `mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit` |

If you have a Mac M4 with 24 GB or more of RAM, you can comfortably use the full BF16 1.7B models for the highest quality output.

---

## 6. Using Qwen3-TTS

### 6.1. Command-Line Interface (CLI)

The mlx-audio library provides the `mlx_audio.tts.generate` CLI module. Below are examples for each model variant.

**Basic TTS with a preset voice (CustomVoice model):**

```bash
python -m mlx_audio.tts.generate \
    --model mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit \
    --text "Hello! Welcome to the world of local text-to-speech on Apple Silicon."
```

**Voice Design (create a voice from a description):**

```bash
python -m mlx_audio.tts.generate \
    --model mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-bf16 \
    --text "The quick brown fox jumps over the lazy dog."
```

**Voice Cloning (Base model with reference audio):**

```bash
python -m mlx_audio.tts.generate \
    --model mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit \
    --text "This sentence is spoken in a cloned voice." \
    --ref_audio ./voices/reference.wav \
    --ref_text "This is the transcript of the reference audio."
```

Common CLI flags include `--output_path` to specify the output directory, `--play` to play the audio immediately after generation, and `--audio_format` to choose between `wav` and `mp3`.

### 6.2. Python API

For more control and integration into your own applications, use the Python API directly.

**Voice Cloning Example:**

```python
from mlx_audio.tts.utils import load_model

model = load_model("mlx-community/Qwen3-TTS-12Hz-0.6B-Base-bf16")
results = list(model.generate(
    text="Hello, welcome to MLX-Audio!",
    ref_audio="sample_audio.wav",
    ref_text="This is what my voice sounds like.",
))

audio = results[0].audio  # mx.array containing the waveform
```

**CustomVoice Example (with emotion control):**

```python
from mlx_audio.tts.utils import load_model

model = load_model("mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-bf16")
results = list(model.generate_custom_voice(
    text="I'm so excited to meet you!",
    speaker="Vivian",
    language="English",
    instruct="Very happy and excited.",
))

audio = results[0].audio
```

**VoiceDesign Example (create any voice):**

```python
from mlx_audio.tts.utils import load_model

model = load_model("mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-bf16")
results = list(model.generate_voice_design(
    text="Big brother, you're back!",
    language="English",
    instruct="A cheerful young female voice with high pitch and energetic tone.",
))

audio = results[0].audio
```

**Saving Audio to a File:**

To save the generated audio to a WAV or MP3 file, use the `mlx_audio.audio_io.write` function:

```python
import mlx.core as mx
from mlx_audio.audio_io import write as audio_write

# Assuming `audio` is the mx.array from the examples above
audio_write("output.wav", audio, 24000)  # 24000 is the sample rate
```

### 6.3. Available Speakers (CustomVoice and Base Models)

The CustomVoice and Base models support the following 9 built-in speakers [1]:

| Speaker | Voice Description | Native Language |
|---|---|---|
| **Vivian** | Bright, slightly edgy young female voice. | Chinese |
| **Serena** | Warm, gentle young female voice. | Chinese |
| **Uncle_Fu** | Seasoned male voice with a low, mellow timbre. | Chinese |
| **Dylan** | Youthful Beijing male voice with a clear, natural timbre. | Chinese (Beijing Dialect) |
| **Eric** | Lively Chengdu male voice with a slightly husky brightness. | Chinese (Sichuan Dialect) |
| **Ryan** | Dynamic male voice with strong rhythmic drive. | English |
| **Aiden** | Sunny American male voice with a clear midrange. | English |
| **Ono_Anna** | Playful Japanese female voice with a light, nimble timbre. | Japanese |
| **Sohee** | Warm Korean female voice with rich emotion. | Korean |

Each speaker can speak any of the 10 supported languages, though the best quality is achieved when using a speaker's native language [1].

### 6.4. Web UI and API Server

mlx-audio also includes a built-in web interface and an OpenAI-compatible REST API server. To start the API server:

```bash
mlx_audio.server --host 0.0.0.0 --port 8000
```

You can then send requests to the server using `curl` or any HTTP client:

```bash
curl -X POST http://localhost:8000/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit",
    "input": "Hello from the API!",
    "voice": "Ryan"
  }' \
  --output speech.wav
```

This is particularly useful for integrating Qwen3-TTS into other applications or workflows that already support the OpenAI TTS API format [3].

---

## 7. Performance and Optimization

### 7.1. MLX vs. Standard PyTorch

The following table, based on community testing on an M4 MacBook Air (fanless), illustrates the dramatic performance difference between running Qwen3-TTS through standard PyTorch versus the MLX-optimized path [5]:

| Metric | Standard PyTorch | MLX |
|---|---|---|
| **RAM Usage** | 10+ GB | 2–3 GB |
| **CPU Temperature** | 80–90 °C | 40–50 °C |
| **Thermal Throttling** | Likely on fanless Macs | Unlikely |

### 7.2. Choosing the Right Quantization

Quantization reduces model size and memory usage by representing weights with fewer bits. The trade-off is a small reduction in output quality. The following table provides guidance:

| Quantization | Disk Size (1.7B) | Quality | Speed | Recommended For |
|---|---|---|---|---|
| **BF16** (full precision) | ~4.5 GB | Highest | Baseline | Macs with 24+ GB RAM |
| **8-bit** | ~0.8 GB | Very Good | Faster | Most users (best balance) |
| **6-bit** | ~0.7 GB | Good | Faster | Memory-constrained setups |
| **4-bit** | ~0.6 GB | Acceptable | Fastest | Minimum viable quality |

For most Mac M4 users, the **8-bit** quantized models represent the sweet spot between quality and performance [7].

### 7.3. Tips for Best Results

**Keep your virtual environment activated.** Always run `source .venv/bin/activate` before using Qwen3-TTS to ensure the correct Python packages are loaded.

**Close other memory-intensive applications.** Since MLX uses the Mac's unified memory, closing browsers with many tabs or other large applications can free up memory for the model.

**Use WAV output when possible.** WAV output does not require ffmpeg and avoids the overhead of MP3 encoding. If you need MP3 for distribution, you can always convert afterward.

**For voice cloning, use clean 5–10 second audio clips.** The Base model works best with clear, noise-free reference audio. Longer clips do not necessarily improve quality.

---

## 8. Troubleshooting

| Issue | Cause | Solution |
|---|---|---|
| `ModuleNotFoundError: No module named 'mlx_audio'` | Virtual environment not activated or mlx-audio not installed. | Run `source .venv/bin/activate` then `pip install -U mlx-audio`. |
| `Model not found` or download errors | Incorrect model name or network issues. | Verify the model ID matches exactly (case-sensitive). Check your internet connection. |
| Audio output is silent or garbled | Incorrect sample rate or audio format issue. | Ensure you are using the correct sample rate (24000 Hz) when saving audio. Install ffmpeg if using MP3. |
| Mac overheats or fans spin loudly | Using PyTorch models instead of MLX, or using BF16 models on a low-RAM machine. | Switch to MLX-quantized models (8-bit recommended). |
| `RuntimeError: Insufficient memory` | Model too large for available RAM. | Use a smaller model (0.6B) or a more aggressive quantization (4-bit). |
| Slow first generation | Model is being downloaded and cached on first use. | Subsequent runs will be much faster. Pre-download models to avoid this. |

---

## 9. Conclusion

Qwen3-TTS represents a major leap forward in open-source text-to-speech technology, and the MLX ecosystem makes it remarkably accessible on Apple Silicon Macs. With the combination of mlx-audio and the pre-converted models from the mlx-community, you can run state-of-the-art voice cloning, voice design, and expressive speech synthesis entirely locally on your Mac M4 — no cloud services, no API keys, and no overheating.

Whether you are building an audiobook pipeline, prototyping a voice assistant, or simply exploring the capabilities of modern TTS, this setup provides a powerful and efficient foundation. The community around MLX and Qwen3-TTS is active and growing, so expect continued improvements in performance, model quality, and ease of use.

---

## References

[1] Qwen Team, "Qwen3-TTS Family is Now Open Sourced: Voice Design, Clone, and Generation!", *Qwen Blog*, January 21, 2026. [https://qwen.ai/blog?id=qwen3tts-0115](https://qwen.ai/blog?id=qwen3tts-0115)

[2] QwenLM, "Qwen3-TTS", *GitHub*. [https://github.com/QwenLM/Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)

[3] Blaizzy (Prince Canuma), "mlx-audio: A text-to-speech (TTS), speech-to-text (STT) and speech-to-speech (STS) library built on Apple's MLX framework", *GitHub*. [https://github.com/Blaizzy/mlx-audio](https://github.com/Blaizzy/mlx-audio)

[4] Apple, "MLX — An array framework for machine learning on Apple Silicon", *GitHub*. [https://github.com/ml-explore/mlx](https://github.com/ml-explore/mlx)

[5] kapi2800, "qwen3-tts-apple-silicon: Run Qwen3-TTS text-to-speech locally on Mac (M1/M2/M3/M4)", *GitHub*, January 31, 2026. [https://github.com/kapi2800/qwen3-tts-apple-silicon](https://github.com/kapi2800/qwen3-tts-apple-silicon)

[6] myByways, "Qwen3-TTS with MLX-Audio on macOS", *myByways Blog*, February 2, 2026. [https://mybyways.com/blog/qwen3-tts-with-mlx-audio-on-macos](https://mybyways.com/blog/qwen3-tts-with-mlx-audio-on-macos)

[7] MLX Community, "Qwen3-TTS Collection", *Hugging Face*, January 30, 2026. [https://huggingface.co/collections/mlx-community/qwen3-tts](https://huggingface.co/collections/mlx-community/qwen3-tts)
