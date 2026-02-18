#!/usr/bin/env python3
"""
Download Qwen3-TTS MLX models WITHOUT HuggingFace CLI.

Usage:
    python3 download-model.py <model_name>
    python3 download-model.py --list          # Show available models
    python3 download-model.py --download-all  # Download recommended models

Examples:
    python3 download-model.py Qwen3-TTS-12Hz-0.6B-Base-8bit
    python3 download-model.py Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit
"""

import sys
import os
import argparse
from pathlib import Path
from typing import Optional

# Available models (mlx-community hosted)
MODELS = {
    # 0.6B Base (Voice Cloning)
    "Qwen3-TTS-12Hz-0.6B-Base-4bit": "mlx-community/Qwen3-TTS-12Hz-0.6B-Base-4bit",
    "Qwen3-TTS-12Hz-0.6B-Base-8bit": "mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit",
    "Qwen3-TTS-12Hz-0.6B-Base-bf16": "mlx-community/Qwen3-TTS-12Hz-0.6B-Base-bf16",

    # 0.6B CustomVoice (9 Preset Voices)
    "Qwen3-TTS-12Hz-0.6B-CustomVoice-4bit": "mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-4bit",
    "Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit": "mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit",
    "Qwen3-TTS-12Hz-0.6B-CustomVoice-bf16": "mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-bf16",

    # 1.7B VoiceDesign (Create Custom Voices)
    "Qwen3-TTS-12Hz-1.7B-VoiceDesign-4bit": "mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-4bit",
    "Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit": "mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit",
    "Qwen3-TTS-12Hz-1.7B-VoiceDesign-bf16": "mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-bf16",

    # 1.7B CustomVoice (9 Preset Voices)
    "Qwen3-TTS-12Hz-1.7B-CustomVoice-4bit": "mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-4bit",
    "Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit": "mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit",
    "Qwen3-TTS-12Hz-1.7B-CustomVoice-bf16": "mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-bf16",
}

# Recommended for typical use
RECOMMENDED = [
    "Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit",  # 9 voices - best for most users
    "Qwen3-TTS-12Hz-0.6B-Base-8bit",         # Voice cloning
]

def download_model(model_name: str, output_dir: Path) -> bool:
    """Download a single model using huggingface_hub."""
    try:
        from huggingface_hub import snapshot_download
    except ImportError:
        print("❌ huggingface_hub not installed")
        print()
        print("Install with:")
        print("  pip install huggingface_hub")
        print()
        print("Note: This is the ONLY time you need to install from HF.")
        print("After models are downloaded to ~/models/tts/, they work offline.")
        sys.exit(1)

    if model_name not in MODELS:
        print(f"❌ Unknown model: {model_name}")
        print()
        print("Available models:")
        list_models()
        return False

    hf_model_id = MODELS[model_name]
    output_path = output_dir / model_name

    print(f"📥 Downloading: {model_name}")
    print(f"   HF ID: {hf_model_id}")
    print(f"   To: {output_path}")
    print()

    try:
        # Download the entire model
        snapshot_download(
            repo_id=hf_model_id,
            local_dir=str(output_path),
            local_dir_use_symlinks=False,  # Actual files, not symlinks
        )
        print()
        print(f"✅ Downloaded to: {output_path}")
        return True

    except Exception as e:
        print(f"❌ Download failed: {e}")
        return False

def list_models():
    """List all available models."""
    print()
    print("Available Models:")
    print("=" * 60)
    print()

    categories = {
        "Voice Cloning (Base - 0.6B)": [m for m in MODELS if "Base" in m],
        "Preset Voices (CustomVoice - 0.6B)": [m for m in MODELS if "CustomVoice" in m and "0.6B" in m],
        "Voice Design (1.7B)": [m for m in MODELS if "VoiceDesign" in m],
        "Preset Voices (CustomVoice - 1.7B)": [m for m in MODELS if "CustomVoice" in m and "1.7B" in m],
    }

    for category, models in categories.items():
        print(f"📌 {category}:")
        for model in sorted(models):
            quantization = model.split("-")[-1]
            is_rec = " ⭐ (Recommended)" if model in RECOMMENDED else ""
            print(f"   • {model:<45} [{quantization}]{is_rec}")
        print()

def main():
    parser = argparse.ArgumentParser(
        description="Download Qwen3-TTS MLX models (no HF CLI needed)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 download-model.py Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit
  python3 download-model.py Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit
  python3 download-model.py --list
  python3 download-model.py --download-all
        """
    )

    parser.add_argument(
        "model",
        nargs="?",
        help="Model name to download"
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List all available models"
    )
    parser.add_argument(
        "--download-all",
        action="store_true",
        help="Download all recommended models"
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path.home() / "models" / "tts",
        help="Download destination (default: ~/models/tts)"
    )

    args = parser.parse_args()

    # Create output directory
    args.output_dir.mkdir(parents=True, exist_ok=True)

    # Handle --list
    if args.list or (not args.model and not args.download_all):
        list_models()
        return

    # Handle --download-all
    if args.download_all:
        print("⏬ Downloading recommended models...")
        print()
        success = True
        for model in RECOMMENDED:
            if not download_model(model, args.output_dir):
                success = False
            print()

        if success:
            print("✅ All recommended models downloaded")
            print(f"   Location: {args.output_dir}")
            print()
            print("They're ready to use offline!")
        else:
            print("⚠️  Some downloads failed")
        return

    # Handle single model download
    if args.model:
        if download_model(args.model, args.output_dir):
            print()
            print(f"✅ Model ready to use offline!")
            print(f"   Location: {args.output_dir / args.model}")
            print()
            print("To use this model, update your scripts to use the local path.")
        return

    parser.print_help()

if __name__ == "__main__":
    main()
