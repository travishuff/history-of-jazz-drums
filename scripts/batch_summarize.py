#!/usr/bin/env python3
"""Transactionally regenerate every combined A/B episode summary."""

from __future__ import annotations

import shutil
import tempfile
import uuid
from pathlib import Path

from .curated_summaries import EPISODES, STEM_TO_PROFILE
from .summarizer import SUMMARY_DIR, build_episode_summary

ROOT = Path(__file__).resolve().parents[1]


def _render_all(transcript_dir: Path) -> dict[str, str]:
    rendered: dict[str, str] = {}
    for profile_key, episode in EPISODES.items():
        filename = f"{episode['output_stem']}_summary.md"
        if filename in rendered:
            raise ValueError(f"Duplicate combined summary filename: {filename}")
        rendered[filename] = build_episode_summary(profile_key, transcript_dir)
    return rendered


def regenerate_summaries(transcript_dir: Path, summary_dir: Path = SUMMARY_DIR) -> None:
    """Replace the managed summary set only after every episode renders."""
    transcript_dir = Path(transcript_dir).resolve()
    summary_dir = Path(summary_dir).resolve()

    # Preflight all profiles and sources before touching the existing summaries.
    rendered = _render_all(transcript_dir)
    managed_names = {f"{stem}_summary.md" for stem in STEM_TO_PROFILE}
    managed_names.update(rendered)

    summary_dir.parent.mkdir(parents=True, exist_ok=True)
    staging_dir = Path(
        tempfile.mkdtemp(prefix=f".{summary_dir.name}-staging-", dir=summary_dir.parent)
    )
    backup_dir = summary_dir.parent / (f".{summary_dir.name}-backup-{uuid.uuid4().hex}")

    try:
        if summary_dir.is_dir():
            shutil.copytree(summary_dir, staging_dir, dirs_exist_ok=True)

        for filename in managed_names:
            (staging_dir / filename).unlink(missing_ok=True)
        for filename, content in rendered.items():
            (staging_dir / filename).write_text(content, encoding="utf-8")

        if summary_dir.exists():
            summary_dir.replace(backup_dir)
        try:
            staging_dir.replace(summary_dir)
        except BaseException:
            if backup_dir.exists() and not summary_dir.exists():
                backup_dir.replace(summary_dir)
            raise
        if backup_dir.exists():
            shutil.rmtree(backup_dir)
    finally:
        if staging_dir.exists():
            shutil.rmtree(staging_dir)


def main() -> None:
    transcript_dir = ROOT / "transcripts"
    print(f"Found {len(EPISODES)} A/B episode pairs to summarize.")
    regenerate_summaries(transcript_dir)
    print(f"Successfully generated {len(EPISODES)} combined A/B summaries.")


if __name__ == "__main__":
    main()
