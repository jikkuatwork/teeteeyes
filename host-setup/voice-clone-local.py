#!/usr/bin/env python3
"""
Voice Cloning with LOCAL model files (no HF download needed).

Downloads to use: Qwen3-TTS-12Hz-0.6B-Base-8bit

Usage:
    # Download model first
    python3 download-model.py Qwen3-TTS-12Hz-0.6B-Base-8bit

    # Then use it:
    python3 voice-clone-local.py voices/my_voice.wav "My transcript" "New text"
"""

import sys
import argparse
from pathlib import Path

def clone_voice(ref_audio_path, ref_text, text_to_generate, model_path=None):
    """Clone a voice using a local model."""
    try:
        from mlx_audio.tts.utils import load_model
        from mlx_audio.audio_io import write as audio_write
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure to run: source .venv/bin/activate")
        sys.exit(1)

    # Default to recommended model
    if model_path is None:
        model_path = Path.home() / "models" / "tts" / "Qwen3-TTS-12Hz-0.6B-Base-8bit"
    else:
        model_path = Path(model_path).expanduser()

    # Verify model exists
    if not model_path.exists():
        print(f"❌ Model not found: {model_path}")
        print()
        print("Download it first with:")
        print("  python3 download-model.py Qwen3-TTS-12Hz-0.6B-Base-8bit")
        sys.exit(1)

    # Verify reference audio exists
    ref_path = Path(ref_audio_path)
    if not ref_path.exists():
        print(f"❌ Reference audio not found: {ref_audio_path}")
        print()
        print("To use voice cloning:")
        print("1. Place a 3-10 second WAV file in 'voices/' directory")
        print("2. Provide the exact transcript")
        print("3. Run: python3 voice-clone-local.py voices/yourvoice.wav 'transcript' 'new text'")
        sys.exit(1)

    print("🎙️  Voice Cloning (Local Model)")
    print("=" * 40)
    print()
    print(f"Model: {model_path.name}")
    print(f"Reference: {ref_audio_path}")
    print(f"Transcript: '{ref_text}'")
    print()
    print("Loading model from: {model_path}")

    try:
        model = load_model(str(model_path))
        print("✓ Model loaded")
    except Exception as e:
        print(f"❌ Failed to load: {e}")
        sys.exit(1)

    # Generate
    print(f"Generating: '{text_to_generate}'")
    print()

    try:
        results = list(model.generate(
            text=text_to_generate,
            ref_audio=str(ref_path),
            ref_text=ref_text,
        ))
        audio = results[0].audio
        print("✓ Audio generated")
    except Exception as e:
        print(f"❌ Generation failed: {e}")
        print()
        print("Troubleshooting:")
        print("- Reference audio should be 3-10 seconds of clear speech")
        print("- Transcript should match exactly what's spoken")
        print("- Audio format: WAV")
        sys.exit(1)

    # Save
    output_dir = Path(__file__).parent / "outputs"
    output_dir.mkdir(exist_ok=True)
    output_file = output_dir / "cloned_voice_local.wav"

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
        description="Clone a voice using local model files",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 voice-clone-local.py voices/me.wav "Hello world" "Good morning"
  python3 voice-clone-local.py voices/sample.wav "Test" "Result" --model ~/models/tts/Qwen3-TTS-12Hz-0.6B-Base-8bit

First download the model:
  python3 download-model.py Qwen3-TTS-12Hz-0.6B-Base-8bit
        """
    )

    parser.add_argument("ref_audio", help="Reference WAV file path")
    parser.add_argument("ref_text", help="Transcript of reference audio")
    parser.add_argument("text", help="Text to synthesize")
    parser.add_argument(
        "--model",
        help="Local model path (default: ~/models/tts/Qwen3-TTS-12Hz-0.6B-Base-8bit)"
    )

    args = parser.parse_args()
    clone_voice(args.ref_audio, args.ref_text, args.text, args.model)

if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("🎙️  Voice Cloning (Local Model)")
        print("=" * 40)
        print()
        print("Interactive mode: Follow the prompts")
        print()
        ref_audio = input("Path to reference WAV: ").strip()
        ref_text = input("Transcript: ").strip()
        text_to_gen = input("Text to synthesize: ").strip()
        model_path = input("Model path (press Enter for default): ").strip()
        print()
        clone_voice(ref_audio, ref_text, text_to_gen, model_path if model_path else None)
    else:
        main()
