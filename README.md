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

- **Process the First Complete A/B Episode:**
  ```bash
  python -m scripts.main --first
  ```

- **Process All Discovered Tracks (Batch Mode):**
  ```bash
  python -m scripts.main --all
  ```

- **Process the Complete Episode Containing a Specific Track:**
  ```bash
  python -m scripts.main --index 5
  ```

- **Retranscribe Even When a Valid Cache Exists:**
  ```bash
  python -m scripts.main --index 5 --model large --force-transcribe
  ```

## Outputs

- `downloads/` - Downloaded `.mpga` audio files
- `transcripts/` - Full timestamped transcriptions (`.txt` and `.json`) plus
  model/source cache metadata (`.meta.json`)
- `summaries/` - Sixteen detailed thematic summaries, each combining Parts A and B (`.md`)

The summaries synthesize each complete A/B episode into explanatory thematic bullets under four core themes and,
when useful, an episode-specific additional theme. Curated profiles in
`scripts/curated_summaries.py` keep the prose readable and historically specific; transcript files
with incomplete audio or transcription are identified rather than silently padded with
unsupported claims. The A and B material is merged seamlessly under each theme, and combined
files use an `_AB_summary.md` suffix.

To regenerate summaries from every `transcripts/*.txt` file without downloading or
transcribing audio again:

```bash
python -m scripts.batch_summarize
```

Batch processing completes all selected transcriptions before it creates any combined
summary. Summary regeneration preflights all 16 episode pairs and swaps the complete set
into place together, so a missing transcript cannot leave a partially updated directory.

Transcription caches are accepted only when their JSON is valid and their metadata matches
both the requested Whisper model and the audio file's SHA-256 fingerprint. Older caches that
do not yet have `.meta.json` metadata are regenerated the next time that track is processed.

## Tests

Run the hermetic unit, failure-path, contract, idempotency, and end-to-end tests locally:

```bash
python -m unittest discover -s tests -v
```

## Repository Layout

- `scripts/` - Downloading, scraping, transcription, summary generation, and curated profile code
- `tests/` - Hermetic unit, failure-path, contract, idempotency, and end-to-end tests
- `transcripts/` - Timestamped source transcripts and transcription JSON
- `summaries/` - Combined A/B thematic episode summaries
