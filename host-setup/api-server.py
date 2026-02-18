#!/usr/bin/env python3
"""
OpenAI-compatible REST API server for Qwen3-TTS.

Provides an OpenAI-compatible /v1/audio/speech endpoint.
Perfect for integrating TTS into other applications.

Usage:
    python3 api-server.py
    # Server runs on http://localhost:8000

Then in another terminal:
    curl -X POST http://localhost:8000/v1/audio/speech \
      -H "Content-Type: application/json" \
      -d '{
        "model": "mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit",
        "input": "Hello from the API!",
        "voice": "Ryan"
      }' \
      --output speech.wav
"""

import sys
import os
from pathlib import Path

def start_api_server():
    """Start the mlx-audio API server."""
    try:
        from mlx_audio.server import app
        import uvicorn
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure to run: source .venv/bin/activate")
        sys.exit(1)

    print("🎙️  Qwen3-TTS MLX API Server")
    print("=" * 50)
    print()

    host = "127.0.0.1"
    port = 8000

    print(f"Starting server on http://{host}:{port}")
    print()
    print("Available endpoints:")
    print(f"  POST   http://{host}:{port}/v1/audio/speech")
    print(f"  GET    http://{host}:{port}/health")
    print(f"  GET    http://{host}:{port}/docs (interactive docs)")
    print()
    print("Example request:")
    print(f"""
  curl -X POST http://{host}:{port}/v1/audio/speech \\
    -H "Content-Type: application/json" \\
    -d '{{
      "model": "mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit",
      "input": "Hello from the API!",
      "voice": "Ryan"
    }}' \\
    --output speech.wav
    """)
    print()
    print("Press Ctrl+C to stop the server")
    print()

    try:
        uvicorn.run(
            app,
            host=host,
            port=port,
            log_level="info"
        )
    except KeyboardInterrupt:
        print()
        print("Server stopped.")
    except Exception as e:
        print(f"❌ Server error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    start_api_server()
