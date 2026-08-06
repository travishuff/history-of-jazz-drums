# History of Jazz Drums - Downloader, Transcriber & Summarizer

A Python application to scrape, download, transcribe, and summarize the 32 audio recordings in Texas State University's **"The History of Jazz Drums"** radio archive (hosted by Mel Lewis and Loren Schoenberg, 1989).

## Project Setup

1. **Create Virtual Environment:**
   ```bash
   python3.12 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

- **Process Track #1 (Single File & Review):**
  ```bash
  python main.py --first
  ```

- **Process All 28 Tracks (Batch Mode):**
  ```bash
  python main.py --all
  ```

- **Process Specific Track:**
  ```bash
  python main.py --index 5
  ```

## Outputs

- `downloads/` - Downloaded `.mpga` audio files
- `transcripts/` - Full timestamped transcriptions (`.txt` & `.json`)
- `summaries/` - Sixteen detailed thematic summaries, each combining Parts A and B (`.md`)

The summaries synthesize each complete A/B episode into explanatory thematic bullets under four core themes and,
when useful, an episode-specific additional theme. Curated profiles in
`curated_summaries.py` keep the prose readable and historically specific; transcript files
with incomplete audio or transcription are identified rather than silently padded with
unsupported claims. The A and B material is merged seamlessly under each theme, and combined
files use an `_AB_summary.md` suffix.

To regenerate summaries from every `transcripts/*.txt` file without downloading or
transcribing audio again:

```bash
python batch_summarize.py
```
