#!/usr/bin/env python3
"""
Voice Design with LOCAL model files (no HF download needed).

Requires: Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit
Needs: 16GB+ RAM

Usage:
    # Download model first
    python3 download-model.py Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit

    # Then use it:
    python3 voice-design-local.py "Hello" "A cheerful young female voice"
"""

import sys
import argparse
from pathlib import Path

def design_voice(text, voice_description, model_path=None):
    """Design a voice using a local model."""
    try:
        from mlx_audio.tts.utils import load_model
        from mlx_audio.audio_io import write as audio_write
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure to run: source .venv/bin/activate")
        sys.exit(1)

    # Default to recommended model
    if model_path is None:
        model_path = Path.home() / "models" / "tts" / "Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit"
    else:
        model_path = Path(model_path).expanduser()

    # Verify model exists
    if not model_path.exists():
        print(f"❌ Model not found: {model_path}")
        print()
        print("Download it first with:")
        print("  python3 download-model.py Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit")
        print()
        print("Note: This is a 1.7B model, requires 16GB+ RAM")
        sys.exit(1)

    print("🎙️  Voice Design (Local Model)")
    print("=" * 40)
    print()
    print(f"Model: {model_path.name}")
    print(f"Voice: '{voice_description}'")
    print()
    print("Loading model from local files...")

    try:
        model = load_model(str(model_path))
        print("✓ Model loaded")
    except Exception as e:
        print(f"❌ Failed to load: {e}")
        print()
        print("Troubleshooting:")
        print("- Ensure you have 16GB+ RAM available")
        print("- Close other applications to free memory")
        print("- Check model directory has all files")
        sys.exit(1)

    # Generate
    print(f"Text: '{text}'")
    print()
    print("Generating audio...")

    try:
        results = list(model.generate_voice_design(
            text=text,
            language="English",
            instruct=voice_description,
        ))
        audio = results[0].audio
        print("✓ Audio generated")
    except Exception as e:
        print(f"❌ Generation failed: {e}")
        print()
        print("Common issues:")
        print("- Not enough RAM (need 16GB+)")
        print("- Voice description too vague")
        sys.exit(1)

    # Save
    output_dir = Path(__file__).parent / "outputs"
    output_dir.mkdir(exist_ok=True)
    output_file = output_dir / "designed_voice_local.wav"

    try:
        audio_write(str(output_file), audio, 24000)
        print(f"✓ Saved to: {output_file}")
        print()
        print("✅ Complete!")
    except Exception as e:
        print(f"❌ Failed to save: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description="Design a voice using local model files",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 voice-design-local.py "Hello" "Cheerful young female voice"
  python3 voice-design-local.py "Welcome" "Deep male voice with accent"
  python3 voice-design-local.py "Testing" "Warm, mature female voice"

First download the model:
  python3 download-model.py Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit

Voice Description Tips:
  - Age/gender: "young female", "elderly male"
  - Tone: "warm", "energetic", "calm"
  - Style: "with an accent", "speaking slowly"
        """
    )

    parser.add_argument("text", help="Text to synthesize")
    parser.add_argument("description", help="Voice description")
    parser.add_argument(
        "--model",
        help="Local model path"
    )

    args = parser.parse_args()
    design_voice(args.text, args.description, args.model)

if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("🎙️  Voice Design (Local Model)")
        print("=" * 40)
        print()
        print("Interactive mode: Follow the prompts")
        print()
        text = input("Text to synthesize: ").strip()
        desc = input("Describe the voice: ").strip()
        model = input("Model path (press Enter for default): ").strip()
        print()
        design_voice(text, desc, model if model else None)
    else:
        main()
