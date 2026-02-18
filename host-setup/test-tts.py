#!/usr/bin/env python3
"""
Quick test: Verify mlx-audio installation and generate sample audio.
No arguments needed — uses a built-in voice.
"""

import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

def test_basic_generation():
    """Test basic TTS generation with CustomVoice model."""
    try:
        from mlx_audio.tts.utils import load_model
        from mlx_audio.audio_io import write as audio_write
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure to run: source .venv/bin/activate")
        sys.exit(1)

    print("🎙️  Qwen3-TTS MLX Test")
    print("=" * 40)
    print()

    # Model selection
    model_id = "mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit"
    print(f"Loading model: {model_id}")
    print("(This may take a minute on first run)")
    print()

    try:
        model = load_model(model_id)
        print("✓ Model loaded")
    except Exception as e:
        print(f"❌ Failed to load model: {e}")
        sys.exit(1)

    # Generate speech
    text = "Hello! Welcome to local text-to-speech on Apple Silicon."
    print(f"Text: '{text}'")
    print()
    print("Generating audio...")

    try:
        results = list(model.generate_custom_voice(
            text=text,
            speaker="Ryan",  # Male voice
            language="English",
        ))

        audio = results[0].audio
        print("✓ Audio generated")
    except Exception as e:
        print(f"❌ Generation failed: {e}")
        sys.exit(1)

    # Save audio
    output_dir = Path(__file__).parent / "outputs"
    output_dir.mkdir(exist_ok=True)
    output_file = output_dir / "test_output.wav"

    try:
        audio_write(str(output_file), audio, 24000)
        print(f"✓ Saved to: {output_file}")
        print()
        print("✅ Test successful!")
        print()
        print("Next, try:")
        print(f"  python3 {Path(__file__).parent / 'voice-clone.py'}")
        print(f"  python3 {Path(__file__).parent / 'voice-design.py'}")
    except Exception as e:
        print(f"❌ Failed to save audio: {e}")
        sys.exit(1)

if __name__ == "__main__":
    test_basic_generation()
