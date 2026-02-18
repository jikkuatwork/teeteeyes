#!/usr/bin/env python3
"""
Voice Design Example: Create a custom voice from a natural language description.

Usage:
    python3 voice-design.py "<text_to_synthesize>" "<voice_description>"

Examples:
    python3 voice-design.py "Hello world" "A cheerful young female voice with high pitch"
    python3 voice-design.py "Testing" "A deep male voice with a slight accent"
    python3 voice-design.py "Welcome" "A warm, mature female voice speaking slowly"
"""

import sys
import argparse
from pathlib import Path

def design_voice(text, voice_description):
    """Design a custom voice and generate speech."""
    try:
        from mlx_audio.tts.utils import load_model
        from mlx_audio.audio_io import write as audio_write
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure to run: source .venv/bin/activate")
        sys.exit(1)

    print("🎙️  Voice Design Example")
    print("=" * 40)
    print()

    # Load model
    model_id = "mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit"
    print(f"Model: {model_id}")
    print(f"Voice description: '{voice_description}'")
    print()
    print("Loading model (may take a minute on first run)...")

    try:
        model = load_model(model_id)
        print("✓ Model loaded")
    except Exception as e:
        print(f"❌ Failed to load model: {e}")
        print()
        print("Note: Voice Design requires the 1.7B model, which needs more RAM")
        print("If you have <16GB, try voice-clone.py or test-tts.py instead")
        sys.exit(1)

    # Generate speech
    print(f"Text: '{text}'")
    print()
    print("Generating audio with designed voice...")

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
        print("Troubleshooting:")
        print("- Ensure you have at least 16GB RAM")
        print("- Describe the voice in natural language")
        print("- Examples: 'bright young voice', 'deep male voice', etc.")
        sys.exit(1)

    # Save audio
    output_dir = Path(__file__).parent / "outputs"
    output_dir.mkdir(exist_ok=True)
    output_file = output_dir / "designed_voice.wav"

    try:
        audio_write(str(output_file), audio, 24000)
        print(f"✓ Saved to: {output_file}")
        print()
        print("✅ Voice design complete!")
    except Exception as e:
        print(f"❌ Failed to save: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description="Design a custom voice and generate speech",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 voice-design.py "Hello world" "A cheerful young female voice with high pitch"
  python3 voice-design.py "Welcome" "A warm, mature female voice speaking slowly"
  python3 voice-design.py "Testing" "A deep male voice with a slight accent"

Voice Description Tips:
  - Be descriptive: "bright", "warm", "energetic", "gentle"
  - Specify age/gender if desired: "young female", "elderly male"
  - Add tone: "excited", "calm", "professional"
  - Include any unique traits: "with an accent", "slightly husky"
        """
    )
    parser.add_argument("text", help="Text to synthesize")
    parser.add_argument("description", help="Description of the voice to create")

    args = parser.parse_args()
    design_voice(args.text, args.description)

if __name__ == "__main__":
    if len(sys.argv) == 1:
        # Interactive mode if no args
        print("🎙️  Voice Design Example")
        print("=" * 40)
        print()
        print("Interactive mode: Follow the prompts")
        print()
        text = input("What text should we synthesize? ").strip()
        description = input("Describe the voice you want: ").strip()
        print()
        design_voice(text, description)
    else:
        main()
