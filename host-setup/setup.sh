#!/bin/bash
# Setup script for Qwen3-TTS MLX on Mac M4
# This script sets up a ready-to-use environment WITHOUT requiring HF CLI

set -e

echo "🎙️  Qwen3-TTS MLX Setup for Mac"
echo "================================"
echo

# Check if we're on macOS
if [[ ! "$OSTYPE" == "darwin"* ]]; then
    echo "❌ This setup is for macOS only"
    exit 1
fi

# Setup directory
SETUP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$SETUP_DIR"
VENV_DIR="$PROJECT_DIR/.venv"

echo "Setup directory: $PROJECT_DIR"
echo

# Step 1: Check Python
echo "1️⃣  Checking Python..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 not found. Install via: brew install python"
    exit 1
fi

PY_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "   Found Python $PY_VERSION"

# Step 2: Create virtual environment
echo
echo "2️⃣  Creating virtual environment..."
if [ -d "$VENV_DIR" ]; then
    echo "   Virtual environment exists, skipping creation"
else
    python3 -m venv "$VENV_DIR"
    echo "   ✓ Created at $VENV_DIR"
fi

# Activate virtual environment
source "$VENV_DIR/bin/activate"
echo "   ✓ Activated"

# Step 3: Upgrade pip
echo
echo "3️⃣  Upgrading pip..."
pip install -U pip setuptools wheel > /dev/null 2>&1
echo "   ✓ Done"

# Step 4: Install mlx-audio
echo
echo "4️⃣  Installing mlx-audio (this may take a few minutes)..."
pip install -U mlx-audio
echo "   ✓ Done"

# Step 5: Verify installation
echo
echo "5️⃣  Verifying installation..."
python3 -c "from mlx_audio.tts.utils import load_model; print('   ✓ mlx-audio imported successfully')" || {
    echo "   ❌ Import failed"
    exit 1
}

# Step 6: Create directory structure
echo
echo "6️⃣  Creating directory structure..."
mkdir -p "$PROJECT_DIR/models"
mkdir -p "$PROJECT_DIR/voices"
mkdir -p "$PROJECT_DIR/outputs"
echo "   ✓ Created models/, voices/, outputs/"

# Done
echo
echo "✅ Setup complete!"
echo
echo "Next steps:"
echo "1. Run: source $VENV_DIR/bin/activate"
echo "2. Try: python3 $PROJECT_DIR/test-tts.py"
echo "3. Or use: python -m mlx_audio.tts.generate --help"
echo
