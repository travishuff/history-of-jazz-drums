# AGENTS.md

Guidance and reference documentation for AI coding agents and developers working on **History of Jazz Drums**.

---

## 1. Project Overview & Objective

**History of Jazz Drums** is a Python application that scrapes, downloads, transcribes, and summarizes the 32 audio recordings (16 two-part episodes) from Texas State University's radio archive *The History of Jazz Drums*, broadcast in 1989 on WKCR-FM New York and co-hosted by Mel Lewis and Lauren Schoenberg.

The pipeline automates:
1. Scraping track listings and direct media URLs from the web archive.
2. Downloading audio files (`.mpga`) with network headers and retry logic.
3. Transcribing audio to text (`.txt`), structured JSON (`.json`), and metadata (`.meta.json`) using `faster-whisper`.
4. Merging Part A and Part B transcript pairs into 16 comprehensive, explanatory thematic summaries (`_AB_summary.md`).

---

## 2. Tech Stack & Environment

- **Language:** Python 3.12+
- **Speech-to-Text:** `faster-whisper` (CTranslate2 implementation of OpenAI Whisper, utilizing int8 CPU quantization)
- **Scraping & HTTP:** `requests`, `beautifulsoup4`
- **Testing:** Standard library `unittest`
- **Environment Notes:**
  - On macOS, `os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"` is set in `transcriber.py` to prevent OpenMP runtime library conflict crashes.
  - Direct audio file downloads from `docs.gato.txst.edu` require standard `User-Agent` and `Referer` headers (`https://media.music.txst.edu/schoenberg/historyofdrums.html`). Outbound requests may require sandbox network bypass depending on execution environment.

---

## 3. Repository Architecture

```
history-of-jazz-drums/
├── README.md               # User-facing project documentation
├── AGENTS.md               # Agent & developer maintenance reference
├── requirements.txt        # Python package dependencies
├── .gitignore              # Ignores .venv/, downloads/*.mpga, __pycache__
├── scripts/                # Core pipeline modules
│   ├── __init__.py
│   ├── main.py             # CLI entry point and 3-phase orchestrator
│   ├── scraper.py          # Web scraper for track titles, URLs, and A/B pairing
│   ├── downloader.py       # Audio downloader with retry backoff & atomic promotion
│   ├── transcriber.py      # faster-whisper transcription & cache validation
│   ├── summarizer.py       # Summarization engine & atomic directory swap
│   ├── batch_summarize.py  # Standalone summary regeneration tool
│   └── curated_summaries.py # Episode profiles, themes, and curated content contract
├── tests/                  # Hermetic unit, failure-path, contract, and E2E tests
│   ├── test_cli_selection.py
│   ├── test_downloader_failures.py
│   ├── test_end_to_end.py
│   ├── test_pipeline.py
│   ├── test_summary_integrity.py
│   └── test_transcriber.py
├── downloads/              # Downloaded .mpga audio files (1.7 GB total)
├── transcripts/            # Timestamped .txt, segment .json, and .meta.json files
├── summaries/              # 16 combined A/B thematic episode summaries (_AB_summary.md)
└── output/                 # Working directory for temporary test artifacts
```

---

## 4. Key Workflows & CLI Commands

All scripts are executed from the project root using `python -m scripts.<module>`.

### Run the Pipeline
```bash
# Process the first episode (Part A & Part B)
python -m scripts.main --first

# Process all 16 episodes (32 tracks) sequentially
python -m scripts.main --all

# Process a specific track index (1-32) along with its paired Part A/B episode track
python -m scripts.main --index 5

# Force re-transcription ignoring existing transcript caches
python -m scripts.main --index 5 --force-transcribe --model large
```

### Regenerate Summaries
```bash
# Regenerate all 16 combined summaries from transcripts without re-downloading or re-transcribing
python -m scripts.batch_summarize
```

### Run Tests
```bash
# Execute the complete test suite
python -m unittest discover -s tests -v
```

---

## 5. Architectural Design Principles & Patterns

1. **Three-Phase Sequential Execution Model:**
   - **Phase 1 (Download):** All requested audio tracks are downloaded before transcription begins.
   - **Phase 2 (Transcribe):** Audio files are transcribed sequentially into `.txt` and `.json`.
   - **Phase 3 (Summarize):** Transcripts are paired into Part A/B episodes and summarized into thematic Markdown documents.

2. **Part A / Part B Episode Pairing:**
   - The archive consists of 32 tracks representing 16 broadcast episodes split into 2 tape sides (A and B).
   - Summaries merge both sides of an episode into a single combined file named `NN_<Title>_AB_summary.md` in `summaries/`.

3. **Atomic Operations & Transactional Integrity:**
   - **Downloads:** Saved to `.tmp` files and promoted atomically upon verifying minimum payload size.
   - **Transcription Caches:** `.meta.json` files store SHA-256 audio fingerprints and Whisper model metadata. Invalid or mismatched caches trigger automatic re-transcription.
   - **Summary Swaps:** `batch_summarize.py` preflights summary generation for all 16 episode pairs. If all pass, the new summaries directory is swapped atomically into place, preventing incomplete or corrupt outputs.

4. **Curated Summarization Contract (`scripts/curated_summaries.py`):**
   - Summaries follow a strict four-theme structure:
     - *Executive Summary & Historical Context*
     - *Theme 1: Instrumental Techniques & Equipment*
     - *Theme 2: Musical Techniques, Accompaniment & Timekeeping*
     - *Theme 3: Innovations, Tap Dance Connection & Stylistic Evolution*
     - *Theme 4: Discography & Historical Recordings Discussed*
   - Bullet points must provide explanatory narrative prose rather than raw timestamped quote dumps.

---

## 6. Guidelines for AI Agents & Maintainers

When modifying or extending this codebase, adhere to the following rules:

- **Run Tests First and Last:** Always execute `python -m unittest discover -s tests -v` before making changes and verify that all 31+ tests pass afterwards.
- **Maintain Hermetic Tests:** Ensure new tests mock HTTP requests, Whisper model loading, and filesystem calls as established in `tests/`.
- **Preserve Caching Mechanics:** Do not alter the SHA-256 calculation or `.meta.json` schema without updating `transcriber.py` and `test_transcriber.py`.
- **Respect Curated Contracts:** When updating summary formatting or adding new episodes, modify `scripts/curated_summaries.py` and ensure `test_summary_integrity.py` validates cleanly.
- **Git Cleanliness:** Never commit temporary test artifacts, `.venv/`, or `.mpga` audio downloads (enforced by `.gitignore`).
