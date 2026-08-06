#!/usr/bin/env python3
"""Regenerate a themed Markdown digest for every text transcript."""

from pathlib import Path

from curated_summaries import EPISODES, STEM_TO_PROFILE
from summarizer import SUMMARY_DIR, generate_episode_summary

ROOT = Path(__file__).resolve().parent


def main() -> None:
    transcript_dir = ROOT / "transcripts"
    print(f"Found {len(EPISODES)} A/B episode pairs to summarize.")

    # Remove only the legacy per-part files known to this archive. Other Markdown files
    # in the directory are left untouched.
    for stem in STEM_TO_PROFILE:
        (SUMMARY_DIR / f"{stem}_summary.md").unlink(missing_ok=True)

    for profile_key in EPISODES:
        generate_episode_summary(profile_key, transcript_dir)

    print(f"\nSuccessfully generated {len(EPISODES)} combined A/B summaries.")


if __name__ == "__main__":
    main()
