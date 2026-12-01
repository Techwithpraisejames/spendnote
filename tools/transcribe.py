"""Test VoxNexus with a 16 kHz mono PCM WAV recording."""
import argparse
import os
import wave
from pathlib import Path
import requests
from dotenv import load_dotenv

def main():
    load_dotenv()
    parser = argparse.ArgumentParser()
    parser.add_argument("audio", type=Path)
    args = parser.parse_args()
    key = os.environ.get("VOXNEXUS_API_KEY")
    if not key:
        parser.error("Set VOXNEXUS_API_KEY in your local .env file.")
    with wave.open(str(args.audio), "rb") as audio:
        if (audio.getframerate(), audio.getnchannels(), audio.getsampwidth()) != (16000, 1, 2):
            parser.error("Use 16 kHz mono 16-bit PCM WAV audio.")
    with args.audio.open("rb") as audio:
        response = requests.post(
            "https://api.voxnexus.ai/v1/stt",
            params={"sample_rate": 16000, "language": "en-US"},
            headers={"Authorization": f"Bearer {key}", "Content-Type": "audio/wav"},
            data=audio,
            timeout=60,
        )
    response.raise_for_status()
    print(response.text)

if __name__ == "__main__":
    main()
