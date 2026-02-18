#!/usr/bin/env python3
"""
Test TTS using LOCAL model files (no HF download needed).

This version loads models from ~/models/tts/<MODEL_NAME>
Perfect for offline use after initial download.

Usage:
    # First download a model:
    python3 download-model.py Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit

    # Then test with it:
    python3 test-tts-local.py

Or specify a model path:
    python3 test-tts-local.py --model ~/models/tts/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit
"""

import sys
import argparse
from pathlib import Path

def test_with_local_model(model_path: str):
    """Test TTS generation using a local model directory."""
    try:
        from mlx_audio.tts.utils import load_model
        from mlx_audio.audio_io import write as audio_write
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure to run: source .venv/bin/activate")
        sys.exit(1)

    # Expand and verify path
    model_path = Path(model_path).expanduser()

    if not model_path.exists():
        print(f"❌ Model directory not found: {model_path}")
        print()
        print("Available models in ~/models/tts/:")
        default_dir = Path.home() / "models" / "tts"
        if default_dir.exists():
            for item in sorted(default_dir.iterdir()):
                if item.is_dir():
                    print(f"  • {item.name}")
        else:
            print("  (no models downloaded yet)")
        print()
        print("To download a model, run:")
        print("  python3 download-model.py --download-all")
        sys.exit(1)

    print("🎙️  Qwen3-TTS MLX Test (Local Model)")
    print("=" * 40)
    print()
    print(f"Model path: {model_path}")
    print()
    print("Loading model...")

    try:
        model = load_model(str(model_path))
        print("✓ Model loaded from local files")
    except Exception as e:
        print(f"❌ Failed to load model: {e}")
        print()
        print("Troubleshooting:")
        print("- Ensure the directory contains all model files")
        print("- Check that download completed successfully")
        print("- Verify the model structure is intact")
        sys.exit(1)

    # Generate speech
    text = "Hello! This is text-to-speech using locally loaded models."
    print(f"Text: '{text}'")
    print()
    print("Generating audio...")

    try:
        results = list(model.generate_custom_voice(
            text=text,
            speaker="Ryan",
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
    output_file = output_dir / "test_local_output.wav"

    try:
        audio_write(str(output_file), audio, 24000)
        print(f"✓ Saved to: {output_file}")
        print()
        print("✅ Test successful!")
        print()
        print("This model works completely offline.")
        print("You can now use it in any of the other scripts.")
    except Exception as e:
        print(f"❌ Failed to save: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description="Test TTS with a local model (no HF download)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 test-tts-local.py
  python3 test-tts-local.py --model ~/models/tts/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit

First, download a model with:
  python3 download-model.py Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit
        """
    )

    parser.add_argument(
        "--model",
        type=str,
        default=str(Path.home() / "models" / "tts" / "Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit"),
        help="Path to local model directory"
    )

    args = parser.parse_args()
    test_with_local_model(args.model)

if __name__ == "__main__":
    main()
