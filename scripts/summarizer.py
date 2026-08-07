#!/usr/bin/env python3
"""Render one curated thematic summary for each combined A/B episode."""

from __future__ import annotations

import sys
from pathlib import Path

from .curated_summaries import (
    EPISODES,
    PROFILES,
    STEM_TO_PROFILE,
    THEME_1,
    THEME_2,
    THEME_3,
    THEME_4,
)

ROOT = Path(__file__).resolve().parents[1]
SUMMARY_DIR = ROOT / "summaries"
CORE_THEMES = (THEME_1, THEME_2, THEME_3, THEME_4)


def _transcript_stem(path: Path) -> str:
    return path.stem.removesuffix("_transcript")


def _render_bullets(lines: list[str], bullets: list[str]) -> None:
    for bullet in bullets:
        lines.append(f"- {bullet.strip()}")
    lines.append("")


def _part_bullets(data: dict, part: str, heading: str) -> list[str]:
    """Return one part's unique bullets without adding a part label."""
    part_data = data["parts"][part]
    bullets: list[str] = []
    if part_data.get("include_common", True):
        common_index = 0 if part == "A" else 1
        common = data["themes"][heading]
        if common_index < len(common):
            bullets.append(common[common_index])
    bullets.extend(part_data["themes"].get(heading, []))
    return bullets


def _resolve_source_stems(profile_key: str, transcript_dir: Path) -> dict[str, str]:
    """Resolve canonical transcript stems, falling back to registered aliases."""
    resolved: dict[str, str] = {}
    for part in ("A", "B"):
        canonical = EPISODES[profile_key]["sources"][part]
        aliases = [
            stem
            for stem, mapping in STEM_TO_PROFILE.items()
            if mapping == (profile_key, part) and stem != canonical
        ]
        candidates = [canonical, *aliases]
        source_stem = next(
            (
                stem
                for stem in candidates
                if (transcript_dir / f"{stem}_transcript.txt").is_file()
            ),
            None,
        )
        if source_stem is None:
            expected = ", ".join(f"{stem}_transcript.txt" for stem in candidates)
            raise FileNotFoundError(
                f"Cannot build combined episode {profile_key!r}; missing Part {part} "
                f"transcript (expected one of: {expected})"
            )
        resolved[part] = source_stem
    return resolved


def build_episode_summary(profile_key: str, transcript_dir: Path) -> str:
    """Build one seamless summary from both transcript halves."""
    try:
        data = PROFILES[profile_key]
        _ = EPISODES[profile_key]
    except KeyError as error:
        raise ValueError(f"Unknown curated episode profile: {profile_key}") from error

    transcript_dir = Path(transcript_dir).resolve()
    source_stems = _resolve_source_stems(profile_key, transcript_dir)
    source_names = {
        part: f"{stem}_transcript.txt" for part, stem in source_stems.items()
    }

    lines = [
        f"# Thematic Summary: {data['title']} (Parts A & B Combined)",
        "",
        "**Source transcripts:**",
        "",
        f"- [{source_names['A']}](../transcripts/{source_names['A']})",
        f"- [{source_names['B']}](../transcripts/{source_names['B']})",
        "",
        "**Broadcast segments:** Parts A & B combined",
        "",
        "## Episode Overview",
        "",
    ]
    _render_bullets(lines, [data["overview"]])

    for heading in CORE_THEMES:
        lines.extend((f"## {heading}", ""))
        bullets = _part_bullets(data, "A", heading) + _part_bullets(data, "B", heading)
        _render_bullets(lines, bullets)

    if data.get("additional"):
        heading, bullets = data["additional"]
        lines.extend((f"## {heading}", ""))
        _render_bullets(lines, bullets)

    for part in ("A", "B"):
        if data["parts"][part].get("additional"):
            heading, bullets = data["parts"][part]["additional"]
            lines.extend((f"## {heading}", ""))
            _render_bullets(lines, bullets)

    return "\n".join(lines).rstrip() + "\n"


def build_summary(transcript_path: Path) -> str:
    """Build the combined episode summary containing the supplied transcript."""
    transcript_path = Path(transcript_path).resolve()
    stem = _transcript_stem(transcript_path)
    try:
        profile_key, _ = STEM_TO_PROFILE[stem]
    except KeyError as error:
        raise ValueError(
            f"No curated explanatory summary is registered for {transcript_path.name}. "
            "Add a profile mapping in curated_summaries.py before generating it."
        ) from error
    return build_episode_summary(profile_key, transcript_path.parent)


def generate_episode_summary(
    profile_key: str, transcript_dir: Path, summary_dir: Path | None = None
) -> Path:
    """Write one combined A/B episode summary atomically."""
    episode = EPISODES[profile_key]
    summary_dir = Path(summary_dir or SUMMARY_DIR)
    summary_dir.mkdir(parents=True, exist_ok=True)
    output_path = summary_dir / f"{episode['output_stem']}_summary.md"
    temporary = output_path.with_suffix(output_path.suffix + ".tmp")
    temporary.write_text(
        build_episode_summary(profile_key, transcript_dir), encoding="utf-8"
    )
    temporary.replace(output_path)
    print(f"Generated combined summary: {output_path.name}")
    return output_path


def generate_summary_from_transcript(
    transcript_path: Path, title: str | None = None
) -> Path:
    """Compatibility wrapper that updates the combined episode for one transcript."""
    del title
    transcript_path = Path(transcript_path).resolve()
    stem = _transcript_stem(transcript_path)
    try:
        profile_key, _ = STEM_TO_PROFILE[stem]
    except KeyError as error:
        raise ValueError(
            f"No combined episode mapping for {transcript_path.name}"
        ) from error
    return generate_episode_summary(profile_key, transcript_path.parent)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(
            "Usage: python -m scripts.summarizer <path_to_transcript_file>"
        )
    generate_summary_from_transcript(Path(sys.argv[1]))
