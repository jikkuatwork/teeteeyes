#!/bin/bash
# Probe script for M4 Mac - check prerequisites for Qwen3-TTS MLX

echo "=== Qwen3-TTS MLX Host Readiness Check ==="
echo

# Check OS
echo "1. Operating System:"
uname -a | grep -i darwin > /dev/null && echo "   ✓ macOS detected" || echo "   ✗ Not macOS"
echo

# Check chip
echo "2. Apple Silicon Chip:"
sysctl -a | grep -i "brand" | grep -i apple > /dev/null && echo "   ✓ Apple Silicon detected" || echo "   ✗ Checking..."
sysctl hw.machine
echo

# Check RAM
echo "3. Memory (RAM):"
TOTAL_RAM=$(sysctl -n hw.memsize)
TOTAL_RAM_GB=$((TOTAL_RAM / 1024 / 1024 / 1024))
echo "   Total: ${TOTAL_RAM_GB} GB"
if [ $TOTAL_RAM_GB -ge 16 ]; then
    echo "   ✓ Sufficient for 1.7B models"
elif [ $TOTAL_RAM_GB -ge 8 ]; then
    echo "   ⚠ Sufficient for 0.6B models only"
else
    echo "   ✗ May struggle with any model"
fi
echo

# Check Python
echo "4. Python Version:"
if command -v python3 &> /dev/null; then
    PY_VERSION=$(python3 --version 2>&1)
    echo "   $PY_VERSION"
    python3 -c "import sys; print('   ✓ Python 3.10+' if sys.version_info >= (3, 10) else '   ✗ Requires 3.10+')"
else
    echo "   ✗ Python3 not found"
fi
echo

# Check Homebrew
echo "5. Homebrew:"
if command -v brew &> /dev/null; then
    echo "   ✓ Installed"
    brew --version | head -1
else
    echo "   ✗ Not installed (needed for ffmpeg)"
fi
echo

# Check ffmpeg
echo "6. ffmpeg:"
if command -v ffmpeg &> /dev/null; then
    echo "   ✓ Installed"
else
    echo "   ⚠ Not installed (optional, only needed for MP3 output)"
fi
echo

# Check git
echo "7. Git:"
if command -v git &> /dev/null; then
    git --version
    echo "   ✓ Installed"
else
    echo "   ⚠ Not installed (optional)"
fi
echo

# Check available disk space
echo "8. Disk Space (Home directory):"
DISK_AVAIL=$(df -h ~ | awk 'NR==2 {print $4}')
echo "   Available: $DISK_AVAIL"
echo "   (Need ~2-5 GB per model)"
echo

echo "=== Summary ==="
echo "If all checks pass above, you're ready to proceed!"
echo "Next step: Copy qwen3-tts-setup folder to your Mac and run setup.sh"
