#!/usr/bin/env python3
"""Download, transcribe, and summarize the History of Jazz Drums archive."""

from __future__ import annotations

import argparse
from pathlib import Path

from .curated_summaries import EPISODES, STEM_TO_PROFILE
from .downloader import download_track
from .scraper import Track, fetch_tracks
from .summarizer import generate_episode_summary
from .transcriber import transcribe_audio


def _track_mapping(track: Track) -> tuple[str, str]:
    stem = Path(track["filename"]).stem
    try:
        return STEM_TO_PROFILE[stem]
    except KeyError as error:
        raise ValueError(
            f"No curated episode mapping exists for discovered track {track['filename']!r}"
        ) from error


def _episode_track_pair(tracks: list[Track], profile_key: str) -> list[Track]:
    """Select one A and one B track, preferring each episode's canonical names."""
    candidates: dict[str, list[Track]] = {"A": [], "B": []}
    for track in tracks:
        try:
            mapped_profile, part = _track_mapping(track)
        except ValueError:
            continue
        if mapped_profile == profile_key:
            candidates[part].append(track)

    selected: list[Track] = []
    for part in ("A", "B"):
        if not candidates[part]:
            raise ValueError(
                f"Episode {profile_key!r} is missing its Part {part} audio track"
            )
        canonical_stem = EPISODES[profile_key]["sources"][part]
        preferred = next(
            (
                track
                for track in candidates[part]
                if Path(track["filename"]).stem == canonical_stem
            ),
            candidates[part][0],
        )
        selected.append(preferred)
    return selected


def _ordered_profile_keys(tracks: list[Track]) -> list[str]:
    mapped = {_track_mapping(track)[0] for track in tracks}
    return [profile_key for profile_key in EPISODES if profile_key in mapped]


def _process_tracks(
    tracks: list[Track],
    profile_keys: list[str],
    model_name: str,
    force_transcribe: bool,
) -> None:
    print("\n==================================================")
    print("PHASE 1: DOWNLOADING AUDIO FILES")
    print("==================================================")
    downloaded = [(track, download_track(track)) for track in tracks]

    print("\n==================================================")
    print("PHASE 2: TRANSCRIBING AUDIO FILES")
    print("==================================================")
    transcript_paths: list[Path] = []
    for track, audio_path in downloaded:
        print(f"\n---> Transcribing Track {track['index']}: {track['title']}")
        transcript_paths.append(
            transcribe_audio(audio_path, model_name=model_name, force=force_transcribe)
        )

    transcript_directories = {path.resolve().parent for path in transcript_paths}
    if len(transcript_directories) != 1:
        raise RuntimeError(
            "Transcripts were unexpectedly written to multiple directories"
        )
    transcript_dir = transcript_directories.pop()

    print("\n==================================================")
    print("PHASE 3: GENERATING COMBINED EPISODE SUMMARIES")
    print("==================================================")
    for profile_key in profile_keys:
        summary_path = generate_episode_summary(profile_key, transcript_dir)
        print(f"Finished episode summary: {summary_path.name}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument(
        "--first", action="store_true", help="Process the first complete A/B episode."
    )
    selection.add_argument(
        "--all", action="store_true", help="Process every discovered track and episode."
    )
    selection.add_argument(
        "--index",
        type=int,
        help="Process the complete episode containing a one-based track index.",
    )
    parser.add_argument(
        "--model", default="base", help="faster-whisper model name (default: base)."
    )
    parser.add_argument(
        "--force-transcribe",
        action="store_true",
        help="Ignore valid transcription caches and run the selected model again.",
    )
    args = parser.parse_args()

    tracks = fetch_tracks()
    if not tracks:
        parser.error("no tracks found on target web page")
    print(f"Fetched {len(tracks)} tracks from webpage.")

    if args.all:
        selected_tracks = tracks
        profile_keys = _ordered_profile_keys(tracks)
        for profile_key in profile_keys:
            _episode_track_pair(tracks, profile_key)
    else:
        if args.first:
            requested_index = 0
        else:
            assert args.index is not None
            requested_index = args.index - 1
        if not 0 <= requested_index < len(tracks):
            parser.error(f"index must be between 1 and {len(tracks)}")
        requested_track = tracks[requested_index]
        profile_key, _ = _track_mapping(requested_track)
        selected_tracks = _episode_track_pair(tracks, profile_key)
        profile_keys = [profile_key]

    _process_tracks(
        selected_tracks,
        profile_keys,
        model_name=args.model,
        force_transcribe=args.force_transcribe,
    )


if __name__ == "__main__":
    main()
