"""Transcribe an expense recording locally with Faster Whisper."""
import argparse
from pathlib import Path

from faster_whisper import WhisperModel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("audio", type=Path)
    parser.add_argument("--model", default="base")
    args = parser.parse_args()
    if not args.audio.is_file():
        parser.error("Audio file not found.")

    model = WhisperModel(args.model, device="cpu", compute_type="int8")
    segments, info = model.transcribe(str(args.audio), language="en", beam_size=5)
    transcript = " ".join(segment.text.strip() for segment in segments).strip()
    print("Transcript:", transcript or "[No speech detected]")
    return 0 if transcript else 1


if __name__ == "__main__":
    raise SystemExit(main())
