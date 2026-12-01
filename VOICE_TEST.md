# Voice pipeline smoke test

Use Python 3.11+ and FFmpeg. Keep recordings and credentials outside the repository.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
```

Set your VoxNexus API key in .env. Never commit it.

Record a sample with Voice Memos, transfer it to your PC, then convert it using FFmpeg (install separately):

```powershell
ffmpeg -i "$HOME\Downloads\expense.m4a" -ac 1 -ar 16000 -c:a pcm_s16le "$HOME\Downloads\expense.wav"
.\.venv\Scripts\python.exe tools/transcribe.py "$HOME\Downloads\expense.wav"
```

Try: Today I spent two thousand five hundred naira on transport and five hundred naira on food.

The script prints the API response locally. This checks transcription only; no transaction data is stored. Use synthetic expenses during testing.
