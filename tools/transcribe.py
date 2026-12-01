"""Test the documented VoxNexus speech-to-text endpoint."""
import argparse
import os
import wave
from pathlib import Path

import requests
from dotenv import load_dotenv


def main():
    load_dotenv(Path(__file__).resolve().parents[1] / ".env", override=True)
    parser = argparse.ArgumentParser()
    parser.add_argument("audio", type=Path)
    args = parser.parse_args()

    key = os.getenv("VOXNEXUS_API_KEY", "").strip()
    if not key:
        parser.error("Set VOXNEXUS_API_KEY in .env.")

    try:
        with wave.open(str(args.audio), "rb") as audio:
            if (audio.getframerate(), audio.getnchannels(), audio.getsampwidth()) != (16000, 1, 2):
                parser.error("Use 16 kHz mono 16-bit PCM WAV audio.")
            if audio.getnframes() == 0:
                parser.error("Audio file is empty.")

        response = requests.post(
            "https://api.voxnexus.ai/v1/stt",
            params={"sample_rate": 16000, "language": "en-US"},
            headers={
                "Authorization": f"Bearer {key}",
                "Content-Type": "audio/wav",
            },
            data=args.audio.read_bytes(),
            timeout=60,
        )
    except (OSError, wave.Error, EOFError) as exc:
        print("Audio error:", exc)
        return 1
    except requests.RequestException as exc:
        print("Network error:", type(exc).__name__)
        return 1

    print("Status code:", response.status_code)
    print("Response:", response.text.replace(key, "[REDACTED]"))

    if response.status_code == 401:
        print("Authentication failed. Check the API key in .env.")
    elif response.status_code >= 500:
        print("Server error. Inspect the response above.")

    return 0 if response.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
