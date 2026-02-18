#!/usr/bin/env python3
"""
Voice Cloning Example: Clone a voice from a reference audio clip.

Usage:
    python3 voice-clone.py <reference_audio.wav> "<text_transcript>" "<text_to_synthesize>"

Example:
    python3 voice-clone.py voices/my_voice.wav "Hello, this is my voice" "I'm speaking in my own voice!"
"""

import sys
import argparse
from pathlib import Path

def clone_voice(ref_audio_path, ref_text, text_to_generate):
    """Clone a voice from reference audio and generate new speech."""
    try:
        from mlx_audio.tts.utils import load_model
        from mlx_audio.audio_io import write as audio_write
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure to run: source .venv/bin/activate")
        sys.exit(1)

    print("🎙️  Voice Cloning Example")
    print("=" * 40)
    print()

    # Verify reference audio exists
    ref_path = Path(ref_audio_path)
    if not ref_path.exists():
        print(f"❌ Reference audio not found: {ref_audio_path}")
        print()
        print("To use voice cloning:")
        print("1. Place a 3-10 second WAV file in 'voices/' directory")
        print("2. Provide the exact transcript of what's spoken in that audio")
        print("3. Run: python3 voice-clone.py voices/yourvoice.wav 'what you said' 'new text'")
        sys.exit(1)

    # Load model
    model_id = "mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit"
    print(f"Model: {model_id}")
    print(f"Reference audio: {ref_audio_path}")
    print(f"Reference transcript: '{ref_text}'")
    print()
    print("Loading model...")

    try:
        model = load_model(model_id)
        print("✓ Model loaded")
    except Exception as e:
        print(f"❌ Failed to load model: {e}")
        sys.exit(1)

    # Generate speech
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
        print("- Audio should be WAV format")
        sys.exit(1)

    # Save audio
    output_dir = Path(__file__).parent / "outputs"
    output_dir.mkdir(exist_ok=True)
    output_file = output_dir / "cloned_voice.wav"

    try:
        audio_write(str(output_file), audio, 24000)
        print(f"✓ Saved to: {output_file}")
        print()
        print("✅ Voice cloning complete!")
    except Exception as e:
        print(f"❌ Failed to save: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description="Clone a voice from reference audio",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 voice-clone.py voices/my_voice.wav "Hello, this is my voice" "I'm speaking in my own voice!"
  python3 voice-clone.py voices/sample.wav "The quick brown fox" "The lazy dog jumped"
        """
    )
    parser.add_argument("ref_audio", help="Path to reference WAV audio file")
    parser.add_argument("ref_text", help="Exact transcript of the reference audio")
    parser.add_argument("text", help="Text to generate with cloned voice")

    args = parser.parse_args()
    clone_voice(args.ref_audio, args.ref_text, args.text)

if __name__ == "__main__":
    if len(sys.argv) == 1:
        # Interactive mode if no args
        print("🎙️  Voice Cloning Example")
        print("=" * 40)
        print()
        print("Interactive mode: Follow the prompts")
        print()
        ref_audio = input("Path to reference WAV: ").strip()
        ref_text = input("What is said in the reference audio? ").strip()
        text_to_gen = input("What should we synthesize? ").strip()
        print()
        clone_voice(ref_audio, ref_text, text_to_gen)
    else:
        main()
