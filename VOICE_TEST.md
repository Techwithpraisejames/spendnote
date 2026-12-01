# Voice pipeline smoke test

Use Python 3.11 or 3.12. Faster Whisper runs on CPU with INT8 quantization. The first run downloads model weights; subsequent transcription can run offline with cached weights. No API key is required.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe tools/transcribe.py "$HOME\Downloads\expense.wav"
```

You can also pass an M4A recording directly. Faster Whisper decodes audio with PyAV.

Try: Today I spent two thousand five hundred naira on transport and five hundred naira on food.

Use synthetic expenses for testing. The script prints a transcript and does not store transactions. Keep recordings and credentials outside the repository.
